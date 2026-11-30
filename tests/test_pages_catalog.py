import io
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError

from CommunityStore import pages_catalog


class CatalogBuildTests(unittest.TestCase):
    def test_build_uses_workflow_token_for_repository_metadata(self):
        from scripts import build_catalog

        response = io.BytesIO(b"[]")
        response.headers = {}
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            config = {"schemaVersion": 1, "owners": ["Example"]}
            (root / build_catalog.trusted_stores.FILENAME).write_text(json.dumps(config), encoding="utf-8")
            with (patch.object(build_catalog, "ROOT", root),
                  patch.dict(os.environ, GITHUB_TOKEN="test-workflow-token"),
                  patch.object(build_catalog.releases, "_open_metadata", return_value=response) as get):
                build_catalog.build(root / "catalog")
            get.assert_called_once()
            request = get.call_args.args[0]
            self.assertEqual(request.get_header("Authorization"), "Bearer test-workflow-token")
            for platform, arch in build_catalog.TARGETS:
                output = root / "catalog" / f"v1-{platform}-{arch}.json"
                self.assertEqual(json.loads(output.read_text(encoding="utf-8"))["owners"], {"Example": []})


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


class IndexedDownloadTests(unittest.TestCase):
    def test_downloads_across_release_and_asset_pages(self):
        from scripts import build_catalog
        repo = "Org/Tool"
        source = {"repo": repo, "name": "Tool", "topics": ["fusion-addin"], "stars": 2}
        base = f"https://api.github.com/repos/{repo}/releases"
        stable = {"id": 1, "tag_name": "v1.0.0"}
        preview = {"id": 2, "tag_name": "v2.0.0", "prerelease": True}
        checksum = {"id": 12, "name": "Tool.zip.sha256", "download_count": 4}
        package = {"id": 11, "name": "Tool.zip", "download_count": 15,
                   "browser_download_url": f"https://github.com/{repo}/releases/download/v1.0.0/Tool.zip",
                   "digest": "sha256:" + "0" * 64}
        pages = {
            ("", 1): ([stable], True),
            ("", 2): ([stable, preview, {"id": 3, "draft": True}], False),
            ("/1/assets", 1): ([package, checksum], True),
            ("/1/assets", 2): ([checksum, {"id": 13, "name": "notes.txt", "download_count": 6}], False),
            ("/2/assets", 1): ([{"id": 14, "name": "demo.png", "download_count": 7}], False),
        }

        def request(url, accept):
            path, page = url.removeprefix(base).split("?per_page=100&page=")
            data, more = pages.pop((path, int(page)))
            response = io.BytesIO(json.dumps(data).encode())
            response.headers = {"Link": 'rel="next"' if more else ""}
            return response

        api = build_catalog.releases
        with (patch.object(api, "public_repositories", return_value=[source]),
              patch.object(api, "request", side_effect=request),
              patch.object(api, "github_json", return_value=stable),
              patch.object(api, "release_identity", return_value={})):
            catalogs, count, _ = build_catalog.build_catalog(["Org"])
        self.assertFalse(pages)
        self.assertEqual(count, 1)
        for owners in catalogs.values():
            row, = pages_catalog.parse({"schemaVersion": 1, "owners": owners})["Org"]
            release = row["release"]
            self.assertEqual(release["totalDownloads"], 32)
            self.assertEqual([item["download_count"] for item in release["history"]], [25, 7])
            self.assertEqual([item["download_count"] for item in release["attachments"]], [15, 4, 6])
            series = api.download_series(repo, release)
            self.assertEqual([row["tag"] for row in series], ["v1.0.0", "v2.0.0"])
            self.assertEqual(series[1]["files"], [["demo.png", 7]])
            package, = release["assets"]
            self.assertEqual((package["name"], package["download_count"]), ("Tool.zip", 15))


class IndexedArtworkTests(unittest.TestCase):
    def test_localized_card_and_details_use_only_published_files(self):
        from PIL import Image
        from CommunityStore import media
        from scripts import build_catalog

        stream = io.BytesIO()
        Image.new("RGB", (960, 640), "blue").save(stream, format="PNG")
        png = stream.getvalue()
        raw = "https://raw.githubusercontent.com/Org/Tool/v1/"
        upstream = {"README.md": b"English", "README.ru.md": b"# RU\n![preview](docs/view.png)",
                    "logo.png": png, "docs/view.png": png}
        source = {"repo": "Org/Tool", "tag": "v1", "iconPaths": ["logo.png"]}
        with tempfile.TemporaryDirectory() as folder:
            directory = Path(folder)
            output = directory / "artwork"
            output.mkdir()
            def tagged(url, *args):
                self.assertTrue(url.startswith(raw))
                payload = upstream.get(url.removeprefix(raw))
                return (payload, "") if payload else None

            with patch.object(media, "fetch", side_effect=tagged):
                indexed = build_catalog.PublishedArtwork(output).localized(source)
            self.assertEqual(set(indexed), {"en", "ru"})
            with Image.open(output / indexed["ru"]["thumbnail"]) as thumb:
                self.assertEqual(thumb.size, (480, 320))

            def pages(url, *args):
                prefix = pages_catalog.BASE + "artwork/"
                self.assertTrue(url.startswith(prefix))
                return (output / url.removeprefix(prefix)).read_bytes(), ""

            cache = media.ArtworkCache(directory / "client")
            with patch.object(media, "fetch", side_effect=pages) as get:
                card = cache.indexed_artwork(pages_catalog.BASE, indexed, "ru", False)
                self.assertEqual(set(card), {"icon", "shot0"})
                self.assertEqual(get.call_count, 2)
                self.assertFalse(any(call.args[0].endswith(".txt") for call in get.call_args_list))
                detail = cache.indexed_artwork(pages_catalog.BASE, indexed, "ru", True)
                self.assertEqual(detail["about"], upstream["README.ru.md"].decode())
                self.assertEqual(detail["readmePaths"], {"docs/view.png": "shot0"})
                self.assertNotEqual(detail["shot0"], card["shot0"])
                fallback = cache.indexed_artwork(pages_catalog.BASE, indexed, "de", True)
                self.assertEqual((fallback["readme"], fallback["about"]), ("README.md", "English"))
