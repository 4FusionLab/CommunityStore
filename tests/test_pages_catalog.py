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
    def test_rate_limit_wait_resumes_at_current_repository(self):
        from scripts import build_catalog

        session = build_catalog.releases.GitHubSession(None)
        session.retry_at = 120
        sources = [{"repo": "org/a"}, {"repo": "org/b"}]
        with (patch.object(build_catalog.releases, "public_repositories", return_value=sources) as repos,
              patch.object(build_catalog.releases, "history",
                           side_effect=[[], build_catalog.releases.RateLimited(), []]) as history,
              patch.object(build_catalog.time, "time", return_value=100),
              patch.object(build_catalog.time, "sleep") as sleep):
            build_catalog.build_catalog(["org"], session)
        self.assertEqual(repos.call_count, 1)
        self.assertEqual([call.args[0] for call in history.call_args_list], ["org/a", "org/b", "org/b"])
        self.assertTrue(all(call.kwargs == {"index_downloads": True} for call in history.call_args_list))
        sleep.assert_called_once_with(21)

    def test_owner_listing_resumes_on_the_limited_page(self):
        from scripts import build_catalog

        api = build_catalog.releases
        first_page = io.BytesIO(b'[{"full_name":"Org/A","name":"A"}]')
        first_page.headers = {"Link": 'rel="next"'}
        second_page = io.BytesIO(b'[{"full_name":"Org/B","name":"B"}]')
        second_page.headers = {}
        limited = HTTPError("", 403, "Forbidden", {"X-RateLimit-Remaining": "0", "X-RateLimit-Reset": "130"}, None)
        session = api.GitHubSession(build_catalog.github_auth.Tokens("test-token"))
        now = 100

        def wait(delay):
            nonlocal now
            now += delay

        with (api.use_session(session),
              patch.object(api, "_open_metadata", side_effect=[first_page, limited, second_page]) as get,
              patch.object(api, "history", return_value=[]) as history,
              patch.object(build_catalog.time, "time", side_effect=lambda: now),
              patch.object(build_catalog.time, "sleep", side_effect=wait) as sleep):
            build_catalog.build_catalog(["Org"], session)
        self.assertEqual([call.args[0].full_url.rsplit("=", 1)[-1] for call in get.call_args_list], ["1", "2", "2"])
        self.assertEqual([call.args[0] for call in history.call_args_list], ["Org/A", "Org/B"])
        sleep.assert_called_once_with(31)

    def test_owner_listing_404_skips_only_that_owner_and_retries_next_build(self):
        from scripts import build_catalog

        api = build_catalog.releases

        def page(owner, *, next_page=False):
            response = io.BytesIO(json.dumps([{"full_name": f"{owner}/Addin", "name": "Addin",
                                               "stargazers_count": 3}]).encode())
            response.headers = {"Link": 'rel="next"'} if next_page else {}
            return response

        missing = HTTPError("", 404, "Not Found", {}, None)
        release = {"tag": "v1.0.0", "assets": [], "download_count": 5}
        session = api.GitHubSession(build_catalog.github_auth.Tokens("test-token"))
        with (api.use_session(session),
              patch.object(api, "_open_metadata", side_effect=[
                    page("Absent", next_page=True), missing, page("Healthy"),
                    page("Absent"), page("Healthy")]),
              patch.object(api, "history", return_value=[release]) as history,
              patch.object(api, "latest_option", return_value=release),
              patch.object(api, "describe_release", return_value={"isAddin": True}),
              patch("builtins.print") as warn):
            catalogs, count, stars = build_catalog.build_catalog(["Absent", "Healthy"], session)
            restored, restored_count, _ = build_catalog.build_catalog(["Absent", "Healthy"], session)

        self.assertEqual((count, stars), (1, {"Absent": 0, "Healthy": 3}))
        self.assertEqual(restored_count, 2)
        for target in build_catalog.TARGETS:
            self.assertEqual(catalogs[target]["Absent"], [])
            self.assertEqual(catalogs[target]["Healthy"][0]["source"]["repo"], "Healthy/Addin")
            self.assertEqual(restored[target]["Absent"][0]["source"]["repo"], "Absent/Addin")
        self.assertEqual([call.args[0] for call in history.call_args_list],
                         ["Healthy/Addin", "Absent/Addin", "Healthy/Addin"])
        warning = warn.call_args.args[0]
        self.assertIn("Absent", warning)
        self.assertIn("404", warning)

    def test_release_timeout_retries_only_the_current_description(self):
        from scripts import build_catalog

        api = build_catalog.releases
        release = {"tag": "v1", "assets": [], "download_count": 1}
        with (patch.object(api, "public_repositories", return_value=[{"repo": "Org/A", "stars": 1}]),
              patch.object(api, "history", return_value=[release]) as history,
              patch.object(api, "latest_option", return_value=release),
              patch.object(api, "describe_release", side_effect=[
                  HTTPError("", 504, "", {}, None), TimeoutError(), {"isAddin": True}]) as describe,
              patch.object(build_catalog.time, "sleep") as sleep):
            catalogs, count, _ = build_catalog.build_catalog(["Org"])
        history.assert_called_once()
        self.assertEqual(describe.call_count, 3)
        self.assertEqual([item.args[0] for item in sleep.call_args_list], [2, 5])
        self.assertEqual(count, 1)
        for owners in catalogs.values():
            self.assertEqual(len(owners["Org"]), 1)

    def test_readme_recovers_after_three_503s_and_caches_result(self):
        from scripts import build_catalog

        publisher = build_catalog.PublishedArtwork(None)
        failures = [HTTPError("", 503, "", {}, None) for _ in range(3)]
        with (patch.object(build_catalog.media, "fetch", side_effect=[*failures, (b"README", {})]) as get,
              patch.object(build_catalog.time, "sleep") as sleep):
            for _ in range(2):
                self.assertEqual(publisher.read("README.md", set()), b"README")
        self.assertEqual(get.call_count, 4)
        self.assertEqual([item.args[0] for item in sleep.call_args_list], [2, 5, 15])

    def test_missing_artwork_is_cached_but_exhausted_retries_are_not(self):
        from scripts import build_catalog

        publisher = build_catalog.PublishedArtwork(None)
        with (patch.object(build_catalog.time, "sleep") as sleep,
              patch.object(build_catalog.media, "fetch", side_effect=HTTPError("", 404, "", {}, None)) as get):
            for _ in range(2):
                self.assertIsNone(publisher.read("missing.png", set(), raster=True))
            get.assert_called_once()
            sleep.assert_not_called()

            get.side_effect = HTTPError("", 503, "", {}, None)
            with self.assertRaises(HTTPError):
                publisher.read("README.md", set())
            self.assertEqual(sleep.call_count, len(build_catalog.RETRY_DELAYS))
            get.side_effect = None
            get.return_value = (b"Recovered", "")
            self.assertEqual(publisher.read("README.md", set()), b"Recovered")

    def test_owner_listing_does_not_hide_other_http_errors(self):
        from scripts import build_catalog

        for status in (401, 403, 500):
            with (self.subTest(status=status),
                  patch.object(build_catalog.releases, "public_repositories",
                               side_effect=HTTPError("", status, "", {}, None)),
                  patch.object(build_catalog.time, "sleep") as sleep,
                  self.assertRaises(HTTPError) as error):
                build_catalog.build_catalog(["Org"])
            expected = build_catalog.RETRY_DELAYS if status == 500 else ()
            self.assertEqual(tuple(item.args[0] for item in sleep.call_args_list), expected)
            self.assertEqual(error.exception.code, status)

    def test_all_owner_404s_abort_instead_of_publishing_empty_catalog(self):
        from scripts import build_catalog

        with (patch.object(build_catalog.releases, "public_repositories",
                           side_effect=[HTTPError("", 404, "", {}, None) for _ in range(2)]),
              patch("builtins.print"),
              self.assertRaisesRegex(RuntimeError, "refusing to publish an empty catalog")):
            build_catalog.build_catalog(["First", "Second"])

    def test_mixed_404_and_empty_listing_leave_previous_catalog_untouched(self):
        from scripts import build_catalog

        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / build_catalog.trusted_stores.FILENAME).write_text(
                json.dumps({"schemaVersion": 1, "owners": ["Absent", "Empty"]}), encoding="utf-8")
            output = root / "new-catalog"
            with (patch.object(build_catalog, "ROOT", root),
                  patch.object(build_catalog.releases, "public_repositories",
                               side_effect=[HTTPError("", 404, "", {}, None), []]),
                  patch("builtins.print"),
                  self.assertRaisesRegex(RuntimeError, "refusing to publish an empty catalog")):
                build_catalog.build(output)
            self.assertFalse(output.exists())

    def test_quota_wait_budget_includes_anonymous_rate_limit(self):
        from scripts import build_catalog

        api = build_catalog.releases
        session = api.GitHubSession(None)
        with (patch.object(api, "_retry_at", 2100),
              patch.object(api, "public_repositories", side_effect=api.RateLimited) as repos,
              patch.object(build_catalog.time, "time", return_value=100),
              patch.object(build_catalog.time, "sleep") as sleep):
            with self.assertRaises(api.RateLimited):
                build_catalog.build_catalog(["org"], session)
        self.assertEqual(repos.call_count, 2)
        sleep.assert_called_once_with(2001)

    def test_ended_session_does_not_wait(self):
        from scripts import build_catalog

        api = build_catalog.releases
        with (patch.object(api, "public_repositories", side_effect=api.SessionEnded),
              patch.object(build_catalog.time, "sleep") as sleep):
            with self.assertRaises(api.SessionEnded):
                build_catalog.build_catalog(["org"])
        sleep.assert_not_called()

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
