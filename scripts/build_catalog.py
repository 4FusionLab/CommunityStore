"""Build the platform catalogs and their artwork for publication."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import io
import json
import os
from pathlib import Path
import tempfile
import time
from http.client import HTTPException
from urllib.error import HTTPError
from urllib.parse import quote

from CommunityStore import github_auth, media, pages_catalog, releases, trusted_stores


ROOT = Path(__file__).resolve().parents[1]


README_LANGUAGES = ("en", "ru", "fr", "de", "pt-BR", "zh-Hans")
TARGETS = (("windows", "x64"), ("mac", "arm64"), ("mac", "x64"))
MAX_QUOTA_WAIT = 65 * 60


def build_catalog(owners, session=None):
    owners = tuple(owners)
    remaining_wait = MAX_QUOTA_WAIT

    def fetch(operation, *args, **kwargs):
        nonlocal remaining_wait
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

    def repositories(owner):
        found = []
        page = 1

        def advance(next_page):
            nonlocal page
            page = next_page

        def read_pages():
            for source in releases.public_repositories(owner, page=page, advance=advance):
                found.append(source)

        fetch(read_pages)
        return found

    catalogs = {target: {owner: [] for owner in owners} for target in TARGETS}
    stars = dict.fromkeys(owners, 0)
    count = 0
    listed_owners = 0
    for owner in owners:
        try:
            sources = repositories(owner)
        except HTTPError as error:
            if error.code != 404:
                raise
            error.close()
            # Do not publish partial results for this owner if a later page failed.
            print(f"Warning: skipping trusted owner {owner} for this build (GitHub repository listing HTTP 404).",
                  flush=True)
            continue
        listed_owners += 1
        for source in sources:
            repo = source["repo"]
            history = fetch(releases.history, repo, index_downloads=True)
            if not history:
                continue
            latest_tag = fetch(releases.latest_option, repo)["tag"]
            total_downloads = sum(option["download_count"] for option in history)
            descriptions = {}
            listed = False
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
                    descriptions[tag] = fetch(releases.describe_release, source, selected, {})
                entry = descriptions[tag]
                if entry["isAddin"]:
                    catalogs[platform, arch][owner].append({
                        "source": source, "release": {**entry, **selected, "history": options,
                                                     "totalDownloads": total_downloads, "historyLatestTag": latest_tag}})
                    listed = True
            if listed:
                count += 1
                stars[owner] += source["stars"]
    if owners and not listed_owners:
        raise RuntimeError("No trusted owner could be listed; refusing to publish an empty catalog.")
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


def publish_artwork(catalogs, output):
    output.mkdir()
    groups = {}
    for owners in catalogs.values():
        for rows in owners.values():
            for row in rows:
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


def build(output):
    token = os.environ.get("GITHUB_TOKEN")
    session = releases.GitHubSession(github_auth.Tokens(token)) if token else None
    with releases.use_session(session):
        directory = json.loads((ROOT / trusted_stores.FILENAME).read_text(encoding="utf-8"))
        catalogs, count, stars = build_catalog(trusted_stores.parse(directory), session)
    output.mkdir(parents=True)
    publish_artwork(catalogs, output / "artwork")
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
    build(parser.parse_args().destination)
