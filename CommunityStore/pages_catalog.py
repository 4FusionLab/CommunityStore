"""Read a platform-specific snapshot from the Community Store Pages site."""
import json
from http.client import HTTPException
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from . import bootstrap, diagnostics, releases
from .core import ORG

BASE = "https://4fusionlab.github.io/CommunityStore/catalog/"
MAX_BYTES = 32 * 1024 * 1024


def parse(document):
    if document["schemaVersion"] != 1 or not isinstance(document["owners"], dict):
        raise ValueError("Invalid catalog schema")
    for owner, rows in document["owners"].items():
        if not ORG.fullmatch(owner) or not isinstance(rows, list):
            raise ValueError("Invalid catalog owner")
        for row in rows:
            source, entry = row["source"], row["release"]
            repo = source["repo"]
            releases.validate_repo(repo)
            if (repo.split("/")[0].casefold() != owner.casefold() or not isinstance(source["name"], str)
                    or not isinstance(entry["identity"], dict) or not isinstance(entry["history"], list)
                    or not isinstance(entry["tag"], str)):
                raise ValueError("Invalid catalog entry")
            row["release"] = releases.refresh_cached_release(entry, repo)
    return document["owners"]


def load(directory):
    arch = "x64" if releases.PLATFORM == "windows" else releases.MAC_ARCH
    filename = f"v1-{releases.PLATFORM}-{arch}.json"
    path = directory / ("pages-" + filename)
    cached, headers = None, {}
    try:
        saved = json.loads(path.read_text(encoding="utf-8"))
        cached = parse(saved["catalog"])
        if saved.get("etag"):
            headers["If-None-Match"] = saved["etag"]
    except (OSError, ValueError, KeyError, AttributeError, TypeError):
        pass
    url = BASE + filename
    try:
        with urlopen(Request(url, headers=headers), timeout=15) as response:
            data = response.read(MAX_BYTES + 1)
            if response.geturl() != url or len(data) > MAX_BYTES:
                raise ValueError("Invalid Pages catalog response")
            document = json.loads(data)
            owners = parse(document)
            etag = response.headers.get("ETag", "")
        directory.mkdir(parents=True, exist_ok=True)
        bootstrap.write_json(path, {"etag": etag, "catalog": document})
        return owners
    except HTTPError as error:
        error.close()
        if error.code != 304:
            diagnostics.failure("catalog.pages_unavailable", error)
    except (OSError, HTTPException, ValueError, KeyError, TypeError, AttributeError) as error:
        diagnostics.failure("catalog.pages_unavailable", error)
    return cached
