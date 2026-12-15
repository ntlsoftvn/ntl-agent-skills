#!/usr/bin/env python3
"""Draw SVG arrowheads as plain triangles instead of <marker>, so every viewer shows them the same way.

PowerPoint and WPS draw an embedded SVG themselves and handle markers badly: they ignore orient
(every head points right, also on vertical arrows), drop the start head of a two-way arrow and size
heads differently. A <polygon> per head looks the same in PowerPoint, WPS, Keynote, browsers and rsvg.

    python3 svg_arrows.py fig.svg [more.svg ...]     rewrite the files in place (idempotent)
    python3 svg_arrows.py --check fig.svg ...        exit 1 if a file still uses markers

Each <line> with marker-end / marker-start becomes the line plus one triangle per head: the tip sits
exactly on the line's end point (so end the line on the target's edge) and the line is shortened under
the head so its stroke never pokes past the tip. Head size follows the stroke width (11 x 9 for 1.6).
The marker colour comes from its <path fill>, else from an id like "ah-F16D22", else the line stroke.
ntl_deck.Deck.diagram() and preview_svg.py apply the same change, so a file with markers still comes
out right in a deck, but keep the source files marker-free (run this script on them).
"""
import re
import sys

HEAD_LEN = 6.9  # head length in stroke widths (11 for a 1.6 stroke)
HEAD_HALF = 2.8  # half the head width in stroke widths (4.5 for a 1.6 stroke)

_MARKER = re.compile(r"<marker\b[^>]*\bid=\"([^\"]+)\"[^>]*>(.*?)</marker>", re.S)
_LINE = re.compile(r"<line\b[^>]*?/>", re.S)


def _attr(tag, name):
    m = re.search(r'\s' + re.escape(name) + r'="([^"]*)"', tag)
    return m.group(1) if m else None


def _num(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def marker_colors(svg):
    out = {}
    for mid, body in _MARKER.findall(svg):
        fill = re.search(r'fill="([^"]+)"', body)
        hexid = re.search(r"([0-9A-Fa-f]{6})$", mid)
        out[mid] = fill.group(1) if fill else (f"#{hexid.group(1)}" if hexid else None)
    return out


def head(x, y, ux, uy, w, color):
    """Triangle with its tip at (x, y), pointing along the unit vector (ux, uy)."""
    L, hw = HEAD_LEN * w, HEAD_HALF * w
    bx, by = x - ux * L, y - uy * L
    pts = [(x, y), (bx - uy * hw, by + ux * hw), (bx + uy * hw, by - ux * hw)]
    return f'<polygon points="{" ".join(_num(a) + "," + _num(b) for a, b in pts)}" fill="{color}"/>'


def expand(svg):
    """Return svg with every marker arrow drawn as line + polygon heads and the marker defs removed."""
    if "marker-" not in svg:
        return svg
    colors = marker_colors(svg)

    def ref(tag, attr):
        v = _attr(tag, attr)
        m = re.match(r"url\(#([^)]+)\)", v or "")
        return m.group(1) if m else None

    def fix(m):
        tag = m.group(0)
        start, end = ref(tag, "marker-start"), ref(tag, "marker-end")
        if not (start or end):
            return tag
        x1, y1, x2, y2 = (float(_attr(tag, k) or 0) for k in ("x1", "y1", "x2", "y2"))
        w = float(_attr(tag, "stroke-width") or 1)
        stroke = _attr(tag, "stroke") or "#000"
        dx, dy = x2 - x1, y2 - y1
        n = (dx * dx + dy * dy) ** 0.5 or 1
        ux, uy = dx / n, dy / n
        cut = (HEAD_LEN - 1) * w  # keep the line under the head's base, never past the tip
        heads, nx1, ny1, nx2, ny2 = [], x1, y1, x2, y2
        if end:
            heads.append(head(x2, y2, ux, uy, w, colors.get(end) or stroke))
            nx2, ny2 = x2 - ux * cut, y2 - uy * cut
        if start:
            heads.append(head(x1, y1, -ux, -uy, w, colors.get(start) or stroke))
            nx1, ny1 = x1 + ux * cut, y1 + uy * cut
        tag = re.sub(r'\s(marker-start|marker-end)="[^"]*"', "", tag)
        for k, v in (("x1", nx1), ("y1", ny1), ("x2", nx2), ("y2", ny2)):
            tag = re.sub(r'(\s' + k + r'=")[^"]*"', lambda mm: mm.group(1) + _num(v) + '"', tag, count=1)
        return tag + "".join(heads)

    svg = _LINE.sub(fix, svg)
    svg = _MARKER.sub("", svg)
    svg = re.sub(r"<defs>\s*</defs>\n?", "", svg)
    return svg


def main(argv):
    check = "--check" in argv
    files = [a for a in argv if a != "--check"]
    if not files:
        sys.exit(__doc__)
    bad = 0
    for f in files:
        text = open(f, encoding="utf-8").read()
        new = expand(text)
        if "<marker" in new or "marker-" in new:
            print(f"{f}: markers left (only <line> arrows are converted)")
            bad = 1
        if check:
            if new != text:
                print(f"{f}: uses <marker> arrowheads; run svg_arrows.py on it")
                bad = 1
        elif new != text:
            open(f, "w", encoding="utf-8").write(new)
            print(f"{f}: arrowheads drawn as polygons")
    sys.exit(bad)


if __name__ == "__main__":
    main(sys.argv[1:])
