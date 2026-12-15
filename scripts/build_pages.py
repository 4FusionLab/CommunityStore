"""Assemble the static site and its shared Marketplace interface."""

import argparse
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]


def build(output):
    source = ROOT / "docs" / "pages"
    package = ROOT / "CommunityStore"
    ui = package / "ui"
    for name in ("browser.css", "browser.js", "catalog-data.js"):
        asset = source / "marketplace" / name
        if not asset.is_file() or not asset.stat().st_size:
            raise ValueError(f"Missing Marketplace browser asset: {name}")

    index = (ui / "index.html").read_text(encoding="utf-8")
    policy = "img-src 'self' data:;"
    details = '  <script src="details.js" defer></script>'
    styles = '  <link rel="stylesheet" href="motion.css">'
    for marker in (policy, details, styles):
        if index.count(marker) != 1:
            raise ValueError(f"Expected exactly one Marketplace template marker: {marker}")
    index = index.replace(policy, policy + " connect-src 'self';")
    index = index.replace(styles, styles + '\n  <link rel="stylesheet" href="browser.css">'
                          '\n  <link rel="icon" href="assets/open-catalog.png">')
    index = index.replace(details, '\n'.join((
        '  <script src="catalog-data.js" defer></script>',
        '  <script src="browser.js" defer></script>',
        details,
    )))

    shutil.copytree(source, output)
    marketplace = output / "marketplace"
    for pattern in ("*.js", "*.css"):
        for path in ui.glob(pattern):
            shutil.copyfile(path, marketplace / path.name)
    for name in ("assets", "vendor"):
        shutil.copytree(ui / name, marketplace / name)
    shutil.copytree(package / "locales", marketplace / "locales")
    (marketplace / "index.html").write_text(index, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="New output directory")
    build(parser.parse_args().output)


if __name__ == "__main__":
    main()
