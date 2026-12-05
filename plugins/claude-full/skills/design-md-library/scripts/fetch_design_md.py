#!/usr/bin/env python3
"""Fetch a getdesign.md DESIGN.md analysis for local project use."""

import argparse
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

RAW_URL = "https://raw.githubusercontent.com/VoltAgent/awesome-design-md/main/design-md/{slug}/DESIGN.md"
README_URL = "https://raw.githubusercontent.com/VoltAgent/awesome-design-md/main/README.md"
SLUG_PATTERN = re.compile(r"^[a-z0-9][a-z0-9-]{0,63}$")
CATALOG_PATTERN = re.compile(r"design-md/([a-z0-9][a-z0-9-]*)/DESIGN\.md")
LICENSE_MARKERS = ("analyzedBy: getdesign.md", "getdesign.md License")
USER_AGENT = "AllForOne-design-md-library/1.0"


def fetch(url: str) -> str:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read().decode("utf-8")


def list_slugs() -> list[str]:
    readme = fetch(README_URL)
    return sorted(set(CATALOG_PATTERN.findall(readme)))


def verify_license(text: str) -> None:
    head = text[:2000]
    missing = [marker for marker in LICENSE_MARKERS if marker not in head]
    if missing:
        raise ValueError(
            "Refusing to write: the fetched file is missing the getdesign.md "
            f"license markers ({', '.join(missing)})."
        )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Fetch a DESIGN.md analysis from the getdesign.md catalog for local use."
    )
    parser.add_argument("slug", nargs="?", help="Design slug, for example anthropic or linear")
    parser.add_argument("--out", default="DESIGN.md", help="Output path (default: DESIGN.md)")
    parser.add_argument("--list", action="store_true", help="List available slugs from upstream")
    parser.add_argument("--force", action="store_true", help="Overwrite an existing output file")
    args = parser.parse_args()

    try:
        if args.list:
            for slug in list_slugs():
                print(slug)
            return 0

        if not args.slug:
            parser.error("a slug is required unless --list is used")
        if not SLUG_PATTERN.match(args.slug):
            print("error: slug must match [a-z0-9][a-z0-9-]*", file=sys.stderr)
            return 2

        output = Path(args.out)
        if output.exists() and not args.force:
            print(f"error: {output} already exists; pass --force to overwrite", file=sys.stderr)
            return 1

        text = fetch(RAW_URL.format(slug=args.slug))
        verify_license(text)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(text, encoding="utf-8", newline="\n")
        print(f"wrote {output} ({len(text)} bytes)")
        print("license: getdesign.md License, personal/internal use only; do not republish publicly")
        return 0
    except urllib.error.HTTPError as error:
        print(f"error: upstream returned HTTP {error.code}", file=sys.stderr)
        return 1
    except (urllib.error.URLError, TimeoutError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())