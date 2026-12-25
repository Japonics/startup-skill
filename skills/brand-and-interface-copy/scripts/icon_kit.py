#!/usr/bin/env python3
"""Write a starter icon kit: a square SVG letter icon, a web app manifest and
the HTML head lines, and check the colour contrast of the mark.

This does not design a logo. It produces a plain, legible placeholder icon
(one or two letters on a solid square) that works at 16 px, so a site can
launch while the real mark is being made, plus the list of PNG files to
export from the final artwork.

Examples:
  python3 scripts/icon_kit.py --letters J --bg "#C8102E" --fg "#FFFFFF" --name "Example" --out ./icons
  python3 scripts/icon_kit.py --letters ab --bg "#0B3D2E" --fg "#F5F1E8" --name "Example" --out ./icons --radius 0

Writes icon.svg, site.webmanifest, head-snippet.html and README.txt into --out
(created if missing; existing files are not overwritten unless --force).
No network use.
"""

import argparse
import json
import os
import re
import sys
from xml.sax.saxutils import escape


def rgb(hexcode):
    m = re.fullmatch(r"#?([0-9a-fA-F]{6}|[0-9a-fA-F]{3})", hexcode.strip())
    if not m:
        raise ValueError(f"Not a hex colour: {hexcode}")
    h = m.group(1)
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def luminance(c):
    def ch(v):
        s = v / 255
        return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(v) for v in c)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    l1, l2 = sorted((luminance(a), luminance(b)), reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


def main():
    ap = argparse.ArgumentParser(description="Write a starter icon kit (SVG letter icon, manifest, head lines) "
                                             "and check the mark's contrast.")
    ap.add_argument("--letters", required=True, help="one or two characters shown on the icon")
    ap.add_argument("--bg", required=True, help="background colour, hex, for example #C8102E")
    ap.add_argument("--fg", required=True, help="letter colour, hex")
    ap.add_argument("--name", required=True, help="product name for the manifest")
    ap.add_argument("--out", required=True, help="folder to write into")
    ap.add_argument("--radius", type=int, default=96, help="corner radius on a 512 grid, 0 for square (default 96)")
    ap.add_argument("--force", action="store_true", help="overwrite existing files")
    a = ap.parse_args()
    letters = a.letters.strip()
    if not 1 <= len(letters) <= 2:
        print("Use one or two characters. More will not be legible at 16 px.", file=sys.stderr)
        return 2
    try:
        bg, fg = rgb(a.bg), rgb(a.fg)
    except ValueError as e:
        print(e, file=sys.stderr)
        return 2
    bg_hex = "#%02X%02X%02X" % bg
    fg_hex = "#%02X%02X%02X" % fg
    ratio = contrast(fg, bg)
    on_white = contrast(bg, (255, 255, 255))
    on_dark = contrast(bg, (18, 18, 18))
    size = 300 if len(letters) == 1 else 220
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" role="img" aria-label="{escape(a.name)}">
  <rect width="512" height="512" rx="{max(0, a.radius)}" fill="{bg_hex}"/>
  <text x="256" y="256" text-anchor="middle" dominant-baseline="central"
        font-family="system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
        font-weight="700" font-size="{size}" fill="{fg_hex}">{escape(letters)}</text>
</svg>
'''
    manifest = {
        "name": a.name, "short_name": a.name[:12],
        "icons": [
            {"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
            {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"},
            {"src": "/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
        ],
        "theme_color": bg_hex, "background_color": "#FFFFFF", "display": "standalone",
    }
    head = '''<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
'''
    readme = f"""Starter icon kit for {a.name}

Colours: background {bg_hex}, letter {fg_hex}
Contrast letter on background: {ratio:.2f}:1 ({'passes' if ratio >= 3 else 'FAILS'} 3:1, the minimum for a graphic that carries meaning; {'passes' if ratio >= 4.5 else 'below'} 4.5:1 for text)
Contrast of the square on white: {on_white:.2f}:1, on a dark background: {on_dark:.2f}:1
(below 3:1 the icon's edge blends into that background: test the tab in light and dark mode)

icon.svg uses the device's own sans-serif font, so the letter looks slightly
different on each system. For the final mark, convert the letter to outlines
in a vector editor, in the font you have a licence for.

Export these PNG files from the final artwork and put them in the site root.
Sizes are the common convention, not a rule from one standard: confirm against the platform documentation you target.

  favicon.ico            32x32 (may also contain 16x16)
  icon.svg               this file, or the final vector
  apple-touch-icon.png   180x180, no transparency, no rounded corners (the system rounds them)
  icon-192.png           192x192
  icon-512.png           512x512 (also the file for social profiles)
  icon-maskable-512.png  512x512 with the mark inside the central safe zone and
                         the background colour filling the whole square

Google shows a favicon in search results if it is square, at least 8x8 px
(larger than 48x48 recommended), at a stable address and crawlable.

Tests before you ship: 16 px in a browser tab; one colour on a black-and-white
print; dark mode; a row of ten competitors' icons; contrast.
"""
    files = {"icon.svg": svg, "site.webmanifest": json.dumps(manifest, indent=2) + "\n",
             "head-snippet.html": head, "README.txt": readme}
    os.makedirs(a.out, exist_ok=True)
    for name, content in files.items():
        path = os.path.join(a.out, name)
        if os.path.exists(path) and not a.force:
            print(f"Exists, not overwritten (use --force): {path}", file=sys.stderr)
            continue
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Wrote {path}")
    print(f"\nContrast letter on background: {ratio:.2f}:1" + ("" if ratio >= 3 else "  << below 3:1, change a colour"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
