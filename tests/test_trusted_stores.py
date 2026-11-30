"""Validate the public list of default GitHub sources offline."""
import io
import json
import unittest
from pathlib import Path
from unittest.mock import patch

from CommunityStore import trusted_stores


class TrustedStoresTests(unittest.TestCase):
    def test_public_config_is_valid_and_outside_shipped_paths(self):
        root = Path(__file__).resolve().parents[1]
        data = json.loads((root / trusted_stores.FILENAME).read_text(encoding="utf-8"))
        self.assertEqual(trusted_stores.parse(data), tuple(trusted_stores.merge_owners(
            data["owners"], data["additionalOwners"])))
        self.assertFalse(any(Path(trusted_stores.FILENAME).match(path)
                             for path in (root / ".github/release-paths.txt").read_text().splitlines()
                             if path and not path.startswith("#")))

    def test_parse_deduplicates_and_rejects_malformed_documents_as_a_whole(self):
        self.assertEqual(trusted_stores.parse({"schemaVersion": 1, "owners": ["Example", "example", "Other"]}),
                         ("Example", "Other"))
        self.assertEqual(trusted_stores.parse({"schemaVersion": 1, "owners": []}), ())
        self.assertEqual(trusted_stores.parse({"schemaVersion": 1, "owners": ["One", "Two"],
                                               "additionalOwners": ["two", "Three"]}), ("One", "Two", "Three"))
        for data in (
            {"schemaVersion": 1, "owners": [], "additionalOwners": None},
            {"schemaVersion": 1, "owners": [], "additionalOwners": ["invalid/login"]},
            None, {"schemaVersion": True, "owners": []}, {"schemaVersion": 2, "owners": []},
            {"schemaVersion": 1, "owners": "Example"}, {"schemaVersion": 1, "owners": ["Example", 7]},
            {"schemaVersion": 1, "owners": ["Example", "https://github.com/Other"]},
            {"schemaVersion": 1, "owners": [], "additionalOwners": "Example"},
            {"schemaVersion": 1, "owners": [], "additionalOwners": [None]},
        ):
            with self.subTest(data=data), self.assertRaises(ValueError):
                trusted_stores.parse(data)

    def test_full_directory_and_flat_offline_cache_round_trip(self):
        owners = [f"publisher-{index:05}" for index in range(2500)]
        directory = {"schemaVersion": 1, "owners": owners[:32],
                     "additionalOwners": ["PUBLISHER-00000", *owners[32:]]}
        payload = json.dumps(directory).encode()
        response = io.BytesIO(payload)
        response.geturl = lambda: trusted_stores.URL
        with patch.object(trusted_stores, "urlopen", return_value=response):
            fetched = trusted_stores.fetch()
        self.assertEqual(fetched, tuple(owners))
        self.assertEqual(trusted_stores.parse({"schemaVersion": 1, "owners": list(fetched)}), fetched)

    def test_fetch_uses_public_raw_endpoint_and_validates_response(self):
        data = b'{"schemaVersion":1,"owners":["NewOwner"]}'

        def response(body, url=trusted_stores.URL):
            stream = io.BytesIO(body)
            stream.geturl = lambda: url
            return stream

        with patch.object(trusted_stores, "urlopen", return_value=response(data)) as opener:
            self.assertEqual(trusted_stores.fetch(), ("NewOwner",))
            request = opener.call_args.args[0]
            self.assertEqual(request.full_url, trusted_stores.URL)
            self.assertIsNone(request.get_header("Authorization"))
        for invalid in (
            response(data, "https://example.com/trusted-stores.json"),
            response(b"invalid JSON"),
        ):
            with patch.object(trusted_stores, "urlopen", return_value=invalid), self.assertRaises(ValueError):
                trusted_stores.fetch()
