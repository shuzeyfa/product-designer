#!/usr/bin/env python3
"""Screenshot a running page at desktop and mobile widths and report obvious breakage."""

from __future__ import annotations

import argparse
from pathlib import Path

from playwright.sync_api import sync_playwright

VIEWPORTS = {"desktop": (1440, 900), "mobile": (375, 812), "narrow": (320, 700)}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("--out", default="screenshots")
    args = parser.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    problems = 0

    with sync_playwright() as p:
        browser = p.chromium.launch()
        for name, (width, height) in VIEWPORTS.items():
            page = browser.new_page(viewport={"width": width, "height": height})
            page.goto(args.url, wait_until="load")
            page.wait_for_timeout(2000)  # let the hero motion finish
            page.screenshot(path=out / f"{name}-first.png")
            # Scroll once so lazy images and reveals load.
            total = page.evaluate("document.documentElement.scrollHeight")
            for y in range(0, total, height):
                page.evaluate("y => window.scrollTo(0, y)", y)
                page.wait_for_timeout(150)
            page.wait_for_timeout(600)
            page.screenshot(path=out / f"{name}-full.png", full_page=True)
            if page.evaluate("document.documentElement.scrollWidth > window.innerWidth"):
                print(f"{name}: page scrolls sideways")
                problems += 1
            broken = page.evaluate(
                "[...document.images].filter(i => i.complete && !i.naturalWidth).map(i => i.src)"
            )
            for src in broken:
                print(f"{name}: broken image {src}")
                problems += 1
            page.close()
        browser.close()

    print(f"{problems} problem(s). Screenshots are in {out}/. Look at them before finishing.")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
