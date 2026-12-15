from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts.build_pages import ROOT, build


class PagesBuildTests(unittest.TestCase):
    def test_build_reuses_palette_and_preserves_static_website(self):
        with TemporaryDirectory() as directory:
            output = Path(directory) / "site"
            build(output)
            marketplace = output / "marketplace"
            index = (marketplace / "index.html").read_text(encoding="utf-8")
            self.assertIn("img-src 'self' data:; connect-src 'self'; base-uri 'none'", index)
            self.assertIn('href="browser.css"', index)
            self.assertLess(index.index('src="catalog-data.js"'), index.index('src="browser.js"'))
            self.assertLess(index.index('src="browser.js"'), index.index('src="details.js"'))
            for name in ("browser.css", "browser.js", "catalog-data.js",
                         "assets/search.svg", "vendor/markdown-it.min.js"):
                with self.subTest(asset=name):
                    self.assertTrue((marketplace / name).is_file())
            package = ROOT / "CommunityStore"
            for locale in (package / "locales").glob("*.json"):
                with self.subTest(locale=locale.name):
                    self.assertEqual((marketplace / "locales" / locale.name).read_bytes(),
                                     locale.read_bytes())
            for name, link in (("index.html", 'href="marketplace/?lang=en"'),
                               ("ru/index.html", 'href="../marketplace/?lang=ru"')):
                with self.subTest(landing=name):
                    self.assertIn(link, (output / name).read_text(encoding="utf-8"))
            self.assertFalse((output / "catalog").exists())
