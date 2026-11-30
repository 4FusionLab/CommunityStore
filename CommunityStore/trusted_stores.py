"""Read the public directory of default Marketplace sources."""
import json
from urllib.request import Request, urlopen

from .core import ORG


# Clients through v1.2.0 read only the first group and reject groups over 32.
LEGACY_GROUP_SIZE = 32
FALLBACK_OWNERS = ("4FusionLab",)
FILENAME = "trusted-stores.json"
URL = "https://raw.githubusercontent.com/4FusionLab/CommunityStore/refs/heads/main/" + FILENAME


def merge_owners(*groups):
    owners = {}
    for group in groups:
        for owner in group:
            if isinstance(owner, str) and ORG.fullmatch(owner):
                owners.setdefault(owner.casefold(), owner)
    return list(owners.values())


def parse(data):
    if (not isinstance(data, dict) or type(data.get("schemaVersion")) is not int
            or data["schemaVersion"] != 1):
        raise ValueError("Invalid trusted sources schema")
    groups = (data.get("owners"), data.get("additionalOwners", []))
    for group in groups:
        if not isinstance(group, list) or any(
                not isinstance(owner, str) or not ORG.fullmatch(owner) for owner in group):
            raise ValueError("Invalid trusted GitHub owners")
    return tuple(merge_owners(*groups))


def fetch():
    # This public file uses GitHub's raw endpoint without account credentials or REST requests.
    request = Request(URL, headers={"Accept": "application/json", "User-Agent": "Fusion-Community-Store"})
    with urlopen(request, timeout=5) as response:
        if response.geturl() != URL:
            raise ValueError("Unexpected trusted sources URL")
        return parse(json.load(response))
