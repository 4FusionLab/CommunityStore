import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError

from CommunityStore import pages_catalog


class PagesCacheTests(unittest.TestCase):
    def test_conditional_request_and_last_good_snapshot(self):
        payload = {"schemaVersion": 1, "owners": {"4FusionLab": []}}
        def response(request, timeout):
            stream = io.BytesIO(json.dumps(payload).encode())
            stream.geturl = lambda: request.full_url
            stream.headers = {"ETag": '"first"'}
            return stream

        with tempfile.TemporaryDirectory() as folder, patch.object(pages_catalog, "urlopen") as get:
            directory = Path(folder)
            get.side_effect = response
            self.assertEqual(pages_catalog.load(directory), payload["owners"])
            get.side_effect = HTTPError("", 304, "", {}, None)
            self.assertEqual(pages_catalog.load(directory), payload["owners"])
            self.assertEqual(get.call_args.args[0].get_header("If-none-match"), '"first"')
            payload = {"invalid": True}
            get.side_effect = response
            self.assertEqual(pages_catalog.load(directory), {"4FusionLab": []})
