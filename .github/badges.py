"""Draws the badges of the README as pills with a gradient: python badges.py FOLDER

shields.io has no pills and no gradients. The workflow next to this file runs it every day and after each release.
"""

import json
import sys
import urllib.request
from pathlib import Path

RELEASES = "https://api.github.com/repos/kitsuneislife/chameleon-releases/releases?per_page=100"
FILE = "Chameleon-Setup.exe"
SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="{wide}" height="28" role="img" aria-label="{label}{said}">
<linearGradient id="g"><stop stop-color="#1f5fc4"/><stop offset=".55" stop-color="#7a4fd0"/><stop offset="1" stop-color="#c8478f"/></linearGradient>
<clipPath id="p"><rect width="{wide}" height="28" rx="14"/></clipPath>
<g clip-path="url(#p)"><rect width="{wide}" height="28" fill="url(#g)"/><rect width="{dark}" height="28" fill="#0b1020" fill-opacity=".45"/></g>
<g fill="#fff" font-family="Verdana,DejaVu Sans,sans-serif" font-size="12" text-anchor="middle">{texts}</g>
</svg>
"""
NARROW, BROAD = "fijlrtI.1 ", "mwMW"


def width(text, bold):
    """About what Verdana takes; textLength makes the letters fit it in any other font."""
    return round(sum(4.9 if c in NARROW else 11.5 if c in BROAD else 7.6 for c in text) * (1.1 if bold else 1))


def pill(label, value):
    """label may be empty: one word on the gradient."""
    texts, x = "", 0
    for text, bold in ((label, False), (value, True)):
        if text:
            letters = width(text, bold)
            texts += f'<text x="{x + 12 + letters / 2}" y="18" textLength="{letters}"{" font-weight='700'" if bold else ""}>{text}</text>'
            x += letters + 24
    return SVG.format(wide=x, dark=x - width(value, True) - 24 if label else 0, label=f"{label}: " if label else "", said=value, texts=texts)


def main(folder):
    with urllib.request.urlopen(RELEASES) as answer:
        releases = [one for one in json.load(answer) if not one["draft"]]
    newest = next(one["tag_name"] for one in releases if not one["prerelease"])
    downloads = sum(file["download_count"] for one in releases for file in one["assets"] if file["name"] == FILE)
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    for name, label, value in (("version", "version", newest), ("downloads", "downloads", f"{downloads:,}"), ("windows", "", "Windows"), ("free", "", "free")):
        (folder / f"{name}.svg").write_text(pill(label, value), encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1])
