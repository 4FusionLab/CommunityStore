"""Build the platform catalogs and their artwork for publication."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import io
import json
import os
import re
import shutil
from pathlib import Path
import tempfile
import time
from http.client import HTTPException
from urllib.error import HTTPError
from urllib.parse import quote, urlsplit

from CommunityStore import github_auth, media, pages_catalog, releases, trusted_stores


ROOT = Path(__file__).resolve().parents[1]


README_LANGUAGES = ("en", "ru", "fr", "de", "pt-BR", "zh-Hans")
TARGETS = (("windows", "x64"), ("mac", "arm64"), ("mac", "x64"))
MAX_QUOTA_WAIT = 65 * 60
MAX_TRANSIENT_ATTEMPTS = 4
ARTWORK_NAME = re.compile(r"[0-9a-f]{64}\.(?:png|jpeg|webp|txt)")
ARTWORK_FIELDS = {"icon", "thumbnail", "text", *(f"shot{i}" for i in range(3)),
                  *(f"readmeShot{i}" for i in range(4))}


class CatalogSession(releases.GitHubSession):
    """Expose the underlying CI network error before the client localizes it."""

    def open_metadata(self, query):
        try:
            return super().open_metadata(query)
        except HTTPError:
            raise
        except (HTTPException, OSError) as error:
            # Metadata URLs contain no credentials; never log request headers.
            print(f"GitHub API {urlsplit(query.full_url).path}: "
                  f"{type(error).__name__}: {error}", flush=True)
            raise


def transient_error(error):
    if isinstance(error, HTTPError):
        return error.code == 408 or 500 <= error.code < 600
    return isinstance(error, (HTTPException, OSError))


def load_previous(directory):
    if directory is None or not directory.exists():
        return None
    previous = {}
    for platform, arch in TARGETS:
        data = (directory / f"v1-{platform}-{arch}.json").read_bytes()
        if len(data) > pages_catalog.MAX_BYTES:
            raise ValueError("Previous catalog exceeds the client download limit")
        # Validate a separate copy: parse refreshes assets for the current host,
        # whereas CI must retain the original platform-specific ranking.
        pages_catalog.parse(json.loads(data))
        previous[platform, arch] = {
            owner.casefold(): rows for owner, rows in json.loads(data)["owners"].items()
        }
    return previous


def build_catalog(owners, session=None, *, previous=None, stale_repos=None):
    remaining_wait = MAX_QUOTA_WAIT
    stale_repos = stale_repos if stale_repos is not None else set()

    def fetch(operation, *args, context, **kwargs):
        nonlocal remaining_wait
        attempts = 0
        while True:
            try:
                return operation(*args, **kwargs)
            except releases.SessionEnded:
                raise
            except releases.RateLimited:
                reset = max(releases.retry_at(session), releases.retry_at())
                now = time.time()
                delay = max(1, reset - now + 1)
                if not reset or delay > remaining_wait:
                    raise
                remaining_wait -= delay
                print(f"GitHub API quota exhausted. Retrying in {delay:.0f} seconds.", flush=True)
                time.sleep(delay)
            except (HTTPError, OSError, HTTPException) as error:
                if not transient_error(error):
                    raise
                attempts += 1
                print(f"Warning: {context}: {type(error).__name__}: {error} "
                      f"(attempt {attempts}/{MAX_TRANSIENT_ATTEMPTS})", flush=True)
                if attempts >= MAX_TRANSIENT_ATTEMPTS:
                    raise
                if isinstance(error, HTTPError):
                    error.close()
                time.sleep(2 ** (attempts - 1))

    def repositories(owner):
        found = []
        page = 1

        def advance(next_page):
            nonlocal page
            page = next_page

        def read_pages():
            for source in releases.public_repositories(owner, page=page, advance=advance):
                found.append(source)

        fetch(read_pages, context=f"repository listing for {owner}")
        return found

    catalogs = {target: {owner: [] for owner in owners} for target in TARGETS}
    skipped_owner = False
    restored = False

    def restore(owner, repo=None):
        nonlocal restored
        restored = True
        names = set()
        for target in TARGETS:
            rows = previous[target].get(owner.casefold(), [])
            for row in rows:
                name = row["source"]["repo"].casefold()
                if repo is None or name == repo.casefold():
                    catalogs[target][owner].append(row)
                    stale_repos.add(name)
                    names.add(name)
        print(f"Warning: using previous catalog for {repo or owner} "
              f"({len(names)} cached repositories).", flush=True)

    for owner in owners:
        try:
            sources = repositories(owner)
        except (HTTPError, OSError, HTTPException) as error:
            if isinstance(error, HTTPError) and error.code == 404:
                error.close()
                skipped_owner = True
                # Do not publish partial results for this owner if a later page failed.
                print(f"Warning: skipping trusted owner {owner} for this build (GitHub repository listing HTTP 404).",
                      flush=True)
                continue
            if previous is None or not transient_error(error):
                raise
            if isinstance(error, HTTPError):
                error.close()
            restore(owner)
            continue
        for source in sources:
            repo = source["repo"]
            # Buffer all platform rows until this repository is completely built.
            # A failed second or third platform must not mix new and cached data.
            rows = {}
            try:
                history = fetch(releases.history, repo, index_downloads=True,
                                context=f"{repo}: release history")
                if not history:
                    continue
                latest_tag = fetch(releases.latest_option, repo, context=f"{repo}: latest release")["tag"]
                total_downloads = sum(option["download_count"] for option in history)
                descriptions = {}
                for platform, arch in TARGETS:
                    def rank(option):
                        return {**option, "assets": releases.ranked_assets(
                            option["assets"], repo, option["tag"], platform, arch)}
                    options = [rank(option) for option in history]
                    current = next((option for option in options if option["tag"] == latest_tag), None)
                    selected = current if current and releases.available(current) else next(
                        (option for option in options if releases.available(option)),
                        current or options[0])
                    tag = selected["tag"]
                    if tag not in descriptions:
                        descriptions[tag] = fetch(releases.describe_release, source, selected, {},
                                                  context=f"{repo}@{tag}: release metadata")
                    entry = descriptions[tag]
                    if entry["isAddin"]:
                        rows[platform, arch] = {
                            "source": source, "release": {**entry, **selected, "history": options,
                                                          "totalDownloads": total_downloads,
                                                          "historyLatestTag": latest_tag}}
            except (HTTPError, OSError, HTTPException) as error:
                if previous is None or not transient_error(error):
                    raise
                if isinstance(error, HTTPError):
                    error.close()
                restore(owner, repo)
                continue
            for target, row in rows.items():
                catalogs[target][owner].append(row)

    # Count each repository once, including rows restored from the last snapshot.
    stars = dict.fromkeys(owners, 0)
    seen = set()
    for by_owner in catalogs.values():
        for owner, rows in by_owner.items():
            for row in rows:
                source = row["source"]
                repo = source["repo"].casefold()
                if repo not in seen:
                    seen.add(repo)
                    stars[owner] += source["stars"]
    count = len(seen)
    if (skipped_owner or restored) and count == 0:
        raise RuntimeError("After skipping unavailable owners or repositories, refusing to publish an empty catalog.")
    return catalogs, count, stars


class PublishedArtwork(media.ArtworkCache):
    def __init__(self, output):
        self.output = output
        self.downloads = {}
        self.thumbnails = {}

    def read(self, url, hosts, *, raster=False, revision="", ttl=media.RELEASE_TTL):
        key = (url, raster)
        if key not in self.downloads:
            for attempt in range(3):
                try:
                    limit = media.IMAGE_LIMIT if raster else media.README_LIMIT
                    response = media.fetch(url, hosts, limit, raster)
                    self.downloads[key] = response[0] if response else None
                    break
                except HTTPError as error:
                    error.close()
                    if error.code in (404, 410):
                        self.downloads[key] = None
                        break
                    if attempt == 2 or error.code < 500 and error.code not in (403, 429):
                        raise
                except (OSError, HTTPException):
                    if attempt == 2:
                        raise
                time.sleep(2 ** attempt)
        return self.downloads[key]

    def publish(self, data, suffix):
        name = hashlib.sha256(data).hexdigest() + "." + suffix
        path = self.output / name
        if not path.exists():
            with tempfile.NamedTemporaryFile(dir=self.output, delete=False) as temporary:
                temporary.write(data)
            os.replace(temporary.name, path)
        return name

    def image(self, url, hosts, *, revision="", ttl=media.RELEASE_TTL):
        data = self.read(url, hosts, raster=True, revision=revision, ttl=ttl)
        if data and (kind := media.image_type(data)):
            return self.publish(data, kind)
        return None

    def thumbnail(self, name):
        from PIL import Image

        try:
            with Image.open(self.output / name) as image:
                if max(image.size) <= 480:
                    return name
                image.thumbnail((480, 480))
                stream = io.BytesIO()
                image.convert("RGBA").save(stream, format="WEBP", quality=80)
        except (OSError, ValueError):
            return name
        data = stream.getvalue()
        return self.publish(data, "webp") if len(data) < (self.output / name).stat().st_size else name

    def readme(self, raw, language):
        names = ("README.md",) if language == "en" else (f"README.{language}.md", "README.md")
        for name in names:
            data = self.read(raw + name, {media.RAW_HOST})
            if data:
                return name, data.decode("utf-8-sig", errors="replace")
        return "", ""

    def localized(self, source):
        locales = {}
        raw = f"https://{media.RAW_HOST}/{source['repo']}/{quote(source['tag'], safe='')}/"
        for language in README_LANGUAGES:
            fields = self.artwork(source, language, True)
            if fields.pop("about", None):
                fields["text"] = self.publish(self.read(raw + fields["readme"], {media.RAW_HOST}), "txt")
            if preview := fields.get("shot0"):
                if preview not in self.thumbnails:
                    self.thumbnails[preview] = self.thumbnail(preview)
                fields["thumbnail"] = self.thumbnails[preview]
            if fields != locales.get("en"):
                locales[language] = fields
        return locales


def publish_artwork(catalogs, output, *, previous_artwork=None, stale_repos=()):
    output.mkdir()
    groups = {}
    for owners in catalogs.values():
        for rows in owners.values():
            for row in rows:
                if row["source"]["repo"].casefold() in stale_repos:
                    for fields in row["release"].get("artwork", {}).values():
                        for field in ARTWORK_FIELDS.intersection(fields):
                            name = fields[field]
                            if not isinstance(name, str) or not ARTWORK_NAME.fullmatch(name):
                                raise ValueError("Invalid cached artwork filename")
                            if not (output / name).exists():
                                shutil.copyfile(previous_artwork / name, output / name)
                    continue
                key = (row["source"]["repo"], row["release"]["tag"])
                groups.setdefault(key, []).append(row)

    def publish(rows):
        source, release = rows[0]["source"], rows[0]["release"]
        publisher = PublishedArtwork(output)
        indexed = publisher.localized({**source, **release["identity"], "tag": release["tag"],
                                       "imageAssets": release["imageAssets"]})
        revision = hashlib.sha256(json.dumps(indexed, sort_keys=True).encode()).hexdigest()
        for row in rows:
            row["release"].update(artwork=indexed, artworkRevision=revision)

    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(publish, groups.values()))


def build(output, previous_directory=None):
    token = os.environ.get("GITHUB_TOKEN")
    session = CatalogSession(github_auth.Tokens(token)) if token else None
    previous = load_previous(previous_directory)
    stale_repos = set()
    with releases.use_session(session):
        directory = json.loads((ROOT / trusted_stores.FILENAME).read_text(encoding="utf-8"))
        catalogs, count, stars = build_catalog(trusted_stores.parse(directory), session,
                                              previous=previous, stale_repos=stale_repos)
    output.mkdir(parents=True)
    publish_artwork(catalogs, output / "artwork",
                    previous_artwork=previous_directory / "artwork" if previous_directory else None,
                    stale_repos=stale_repos)
    for (platform, arch), owners in catalogs.items():
        for entries in owners.values():
            entries.sort(key=lambda entry: entry["source"]["repo"].casefold())
        payload = json.dumps(
            {"schemaVersion": 1, "owners": owners}, ensure_ascii=False,
            separators=(",", ":"), sort_keys=True).encode("utf-8")
        if len(payload) > pages_catalog.MAX_BYTES:
            raise ValueError("Catalog exceeds the client download limit")
        (output / f"v1-{platform}-{arch}.json").write_bytes(payload)
    (output / "author-stars.js").write_text(
        "const catalogAuthorStars = " + json.dumps(stars, indent=2) + ";\n"
        + f"const catalogAddinCount = {count};\n", encoding="utf-8",
    )
    print(f"Built the catalog with {count} add-ins.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--previous", type=Path, help="Last published catalog snapshot")
    args = parser.parse_args()
    build(args.destination, args.previous)
