"""HTML slides from the CONTENT block of a .pptx build script (one content source for both formats).

A deck's HTML script imports this module, writes its own build(C, T, img_dir, out_dir) that returns the slides as
(id, section, title or None, body) tuples (the cover is ("cover", "Intro", None, None)), and calls run(build):

    import ntl_html_slides as hs
    def build(C, T, img_dir, out_dir):
        return [("cover", "Intro", None, None), ("agenda", "Intro", "Agenda", None),
                ("summary", "Summary", "Summary", hs.cards(C["summary"]))]
    if __name__ == "__main__":
        hs.run(build, doc_type="Proposal")

    python3 <deck>_html.py <build_deck.py> <out_dir> [diagram_dir] [--png]

Writes out_dir/deck.css, out_dir/slides/<id>.html (one <section> per slide), out_dir/deck.json (order, sections),
out_dir/img/ (logo, diagram PNGs) and out_dir/index.html (all slides with the DejaVu fonts, for a local check).
Result marks are typed as 〇 △ ✕ in their colours, with the per-mark sizes of the .pptx (ntl.MARK_SCALE: △ is set
larger so the 3 look the same size). A slide viewer that allows only text in <table> cells gets mark tables as one CSS
grid per row (.gt .r) with each mark a <p> straight in its cell (keeps a 9-column matrix under 200 elements).
Titles use ntl.title_size, as in the .pptx; text is Verdana first, as in the .pptx.
--png renders index.html with Chrome headless into out_dir/preview/ (one PNG per slide and a contact sheet with Pillow).
Every slide is checked: tags closed once, at most 200 elements, no old mark spelling (○ × instead of 〇 ✕).
"""
import html
import json
import os
import re
import shutil
import subprocess
import sys
from html.parser import HTMLParser

NTL_STYLE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(NTL_STYLE, "scripts"))
import ntl_deck as ntl  # noqa: E402

CSS = os.path.join(NTL_STYLE, "assets", "html_slides.css")
H = {k: "#" + v for k, v in ntl.H.items()}
MARK = ntl.MARKS  # 〇 positive, △ neutral, ✕ negative
MAX_ELEMENTS = 200


def load_content(build_script):
    """C (and TITLES when the block defines it) from the CONTENT block of a build script."""
    src = open(build_script, encoding="utf-8").read()
    m = re.search(r"^# =+ CONTENT =+\n(.*?)^# =+\n", src, re.S | re.M)
    if not m:
        sys.exit(f"No CONTENT block in {build_script}")
    ns = {"H": ntl.H}
    exec(m.group(1), ns)
    return ns["C"], ns.get("TITLES", {})


def e(text):
    return html.escape(str(text), quote=False)


def mark(kind, px=28):
    kind = ntl.MARK_ALIASES.get(kind, kind)
    label = MARK[kind]
    size = round(px * ntl.MARK_SCALE[kind], 1)
    return f'<p class="mk" aria-label="{label}" style="color:{H[label]};font-size:{size}px">{kind}</p>'


def legend(extra=""):
    items = "".join(f'<div class="li">{mark(k, 24)}<p>{MARK[k]}</p></div>' for k in MARK)
    return f'<div class="lg">{items}{extra}</div>'


def grid(head, rows, cols, pick=None, left=(0,)):
    """Table as rows of CSS grids: a cell that is exactly 〇, △ or ✕ becomes a coloured mark, with no wrapper element."""
    def row(cells, cls):
        out = []
        for j, v in enumerate(cells):
            if ntl.MARK_ALIASES.get(v, v) in MARK and cls != "r h":
                out.append(mark(v))
            else:
                c = ("k" if j == 0 and cls != "r h" else "") + ("" if j in left else " c")
                out.append(f'<p class="{c.strip()}">{e(v)}</p>' if c.strip() else f"<p>{e(v)}</p>")
        return f'<div class="{cls}" style="grid-template-columns:{cols}">{"".join(out)}</div>'
    return ('<div class="gt">' + row(head, "r h")
            + "".join(row(r, "r pk" if i == pick else "r") for i, r in enumerate(rows)) + "</div>")


def table(head, rows, widths=(), cls=""):
    ths = "".join(f'<th{f" style=\"width:{w}px\"" if w else ""}>{e(h)}</th>'
                  for h, w in zip(head, list(widths) + [None] * len(head)))
    trs = "".join("<tr>" + "".join(f'<td{" class=\"k\"" if j == 0 else ""}>{e(v)}</td>' for j, v in enumerate(r)) + "</tr>"
                  for r in rows)
    return f'<table{f" class=\"{cls}\"" if cls else ""}><tr>{ths}</tr>{trs}</table>'


def steps(items, hot=False, big=False, hot_last=False):
    """Numbered points (d.numbered in the .pptx): items are (title, text)."""
    out = []
    for i, (t, body) in enumerate(items):
        dot = "dot hot" if hot or (hot_last and i == len(items) - 1) else "dot"
        out.append(f'<div class="step"><p class="{dot}">{i + 1}</p><div><h3>{e(t)}</h3><p>{e(body)}</p></div></div>')
    return f'<div class="steps{" big" if big else ""}">{"".join(out)}</div>'


def cards(items, cols=3, hot=(), cls=""):
    """Cards (d.card): items are (title, text); indexes in hot get the orange top bar."""
    out = "".join(f'<div class="card{" hot" if i in hot else ""}"><h3>{e(t)}</h3><p>{e(b)}</p></div>'
                  for i, (t, b) in enumerate(items))
    return f'<div class="cards cols{cols}{" " + cls if cls else ""}">{out}</div>'


def stats(items):
    """Big numbers (d.stats): items are (value, label)."""
    return '<div class="stats">' + "".join(f'<div class="stat"><p class="num">{e(n)}</p><p class="lbl">{e(lab)}</p></div>'
                                           for n, lab in items) + "</div>"


def gantt(phases, weeks, block):
    """Gantt rows (d.gantt): phases are (name, team, from_week, to_week, MD, colour?, optional?)."""
    labels = "".join(f'<span style="width:{100 * block / weeks:.0f}%">W{w}</span>' for w in range(1, weeks + 1, block))
    rows = [f'<div class="grow ghead"><p class="gname">Phase</p><p class="gteam">Team</p><div class="gtrack hd">{labels}</div><p class="gmd">MD</p></div>']
    for ph in phases:
        name, team, w0, w1, md = ph[:5]
        col = ph[5] if len(ph) > 5 and ph[5] else ntl.H["navy2"]
        col = "#F9B98F" if len(ph) > 6 and ph[6] else "#" + col
        opt = " opt" if len(ph) > 6 and ph[6] else ""
        rows.append(f'<div class="grow{opt}"><p class="gname">{e(name)}</p><p class="gteam">{e(team)}</p><div class="gtrack">'
                    f'<div style="width:{100 * (w0 - 1) / weeks:.2f}%"></div><div class="gbar" style="width:{100 * (w1 - w0 + 1) / weeks:.2f}%;background:{col}"></div>'
                    f'</div><p class="gmd">{md}</p></div>')
    return f'<div class="gantt">{"".join(rows)}</div>'


def bars(labels, values, fmt="{}", width=520):
    """Horizontal bars (d.bar_chart): the longest bar is width px."""
    peak = max(values)
    return '<div class="bars">' + "".join(
        f'<div class="bar"><p class="lab">{e(lab)}</p><div class="fill" style="width:{width * v / peak:.0f}px"></div><p>{e(fmt.format(v))}</p></div>'
        for lab, v in zip(labels, values)) + "</div>"


def diagram(name, img_dir, out_dir):
    """The PNG of a diagram (rendered by preview_svg.py --scale 3), or a placeholder box when it is missing."""
    png = os.path.join(img_dir, name + ".png")
    if os.path.exists(png):
        os.makedirs(os.path.join(out_dir, "img"), exist_ok=True)
        shutil.copy(png, os.path.join(out_dir, "img", name + ".png"))
        return f'<img class="dg" src="img/{name}.png" alt="{name} diagram">'
    return f'<div class="dg ph"><p>{name}.svg</p></div>'


def cover(C, doc_type):
    return ('<section id="cover" class="cover">\n'
            '<svg class="tri1" viewBox="0 0 620 600" preserveAspectRatio="none" aria-hidden="true"><polygon points="0,0 620,0 620,600" fill="#F16D22"/></svg>'
            '<svg class="tri2" viewBox="0 0 520 480" preserveAspectRatio="none" aria-hidden="true"><polygon points="520,0 520,480 0,480" fill="#3B5690"/></svg>\n'
            '<img class="logo" src="img/logo-white.png" alt="NTL Software">\n'
            f'<p class="kicker">NTL SOFTWARE · {e(doc_type.upper())}</p>\n'
            f'<h1>{e(C["project"])}</h1>\n<div class="crule"></div>\n<p class="sub">{e(C["subtitle"])}</p>\n'
            f'<p class="ver"><b>Version {e(C["version"])}</b> · {e(C["date"])}</p>\n</section>\n')


def assemble(S, C, doc_type, intro=("Intro", "Summary")):
    """Wrap the bodies of S in sections with title, rule, footer and "N / total"; fill the agenda from the sections.
    Returns (slides by id, order, sections for deck.json). The agenda lists every section but intro[0]."""
    total_n = len(S)
    starts = {}
    for i, (_, sec, _, _) in enumerate(S, 1):
        starts.setdefault(sec, i)
    ag = "".join(f'<div class="ag"><span class="agn">{k:02d}</span><span class="agt">{e(sec)}</span><span class="agp">p. {p}</span></div>'
                 for k, (sec, p) in enumerate(((s, p) for s, p in starts.items() if s != intro[0]), 1))
    foot = f'<p>NTL Software · {e(C["project"])} · {e(doc_type)}</p>'
    slides = {}
    for i, (sid, sec, title, body) in enumerate(S, 1):
        if sid == "cover":
            slides[sid] = cover(C, doc_type)
            continue
        if sid == "agenda":
            body = f'<div class="agenda">{ag}</div>'
        size = 2 * ntl.title_size(title)
        h2 = f'<h2 style="font-size:{size:g}px">' if size < 2 * ntl.TITLE_PT else "<h2>"
        slides[sid] = (f'<section id="{sid}">\n{h2}{e(title)}</h2>\n<div class="rule"></div>\n{body}\n'
                       f'<div class="foot">{foot}<p class="pg">{i} / {total_n}</p></div>\n</section>\n')
    sections, order = {}, [s[0] for s in S]
    for sid, sec, _, _ in S:
        key = intro[0] if sec in intro else sec
        sections.setdefault(key, {"description": key, "start": sid})
    return slides, order, sections


class Check(HTMLParser):
    VOID = {"img", "br", "circle", "path", "polygon", "meta", "link"}

    def __init__(self):
        super().__init__()
        self.stack, self.errors, self.count, self.svg = [], [], 0, 0

    def handle_starttag(self, tag, attrs):
        self.count += 1
        if tag == "svg":
            self.svg += 1
        if tag not in self.VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in self.VOID:
            return
        if tag == "svg":
            self.svg -= 1
        if self.stack and self.stack[-1] == tag:
            self.stack.pop()
        else:
            self.errors.append(f"unexpected </{tag}>")

    def handle_data(self, data):
        bad = set(data) & set(ntl.MARK_ALIASES)
        if bad:
            self.errors.append("old mark spelling (use 〇 △ ✕): " + "".join(sorted(bad)))


def check(slides):
    ok = True
    for sid, h in slides.items():
        c = Check()
        c.feed(h)
        problems = c.errors + ([f"unclosed {c.stack}"] if c.stack else []) + \
            ([f"{c.count} elements > {MAX_ELEMENTS}"] if c.count > MAX_ELEMENTS else [])
        if problems:
            ok = False
            print(f"⚠ {sid}: " + "; ".join(problems))
    return ok


def write(out_dir, slides, order, sections, title, css=CSS):
    os.makedirs(os.path.join(out_dir, "slides"), exist_ok=True)
    os.makedirs(os.path.join(out_dir, "img"), exist_ok=True)
    shutil.copy(os.path.join(NTL_STYLE, "assets", "logo-white.png"), os.path.join(out_dir, "img", "logo-white.png"))
    for sid, h in slides.items():
        open(os.path.join(out_dir, "slides", sid + ".html"), "w", encoding="utf-8").write(h)
    shutil.copy(css, os.path.join(out_dir, "deck.css"))
    json.dump({"title": title, "order": order, "sections": sections},
              open(os.path.join(out_dir, "deck.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    fonts = os.path.join(NTL_STYLE, "assets", "fonts")
    face = "".join(f"@font-face{{font-family:'DejaVu Sans';src:url('file://{fonts}/{f}');{s}}}"
                   for f, s in (("DejaVuSans.ttf", ""), ("DejaVuSans-Bold.ttf", "font-weight:700"), ("DejaVuSans-Oblique.ttf", "font-style:italic")))
    page = ("<!DOCTYPE html><html><head><meta charset='utf-8'><link rel='stylesheet' href='deck.css'><style>" + face +
            "body{margin:0}section{width:1920px;height:1080px;position:relative;overflow:hidden;box-sizing:border-box}</style></head><body>\n"
            + "".join(slides[s] for s in order) + "</body></html>\n")
    open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8").write(page)


def render(out_dir, n):
    from build_html import find_chrome
    prev = os.path.join(out_dir, "preview")
    os.makedirs(prev, exist_ok=True)
    full = os.path.join(prev, "all.png")
    subprocess.run([find_chrome(), "--headless=new", "--disable-gpu", "--allow-file-access-from-files", "--hide-scrollbars",
                    f"--window-size=1920,{1080 * n}", f"--screenshot={os.path.abspath(full)}",
                    "file://" + os.path.abspath(os.path.join(out_dir, "index.html"))], check=True, capture_output=True)
    try:
        from PIL import Image
    except ImportError:
        print(f"preview: {full} (install Pillow for one PNG per slide)")
        return
    im = Image.open(full).convert("RGB")
    sheet = Image.new("RGB", (4 * 480, ((n + 3) // 4) * 270), "white")
    for i in range(n):
        sl = im.crop((0, i * 1080, 1920, (i + 1) * 1080))
        sl.save(os.path.join(prev, f"{i + 1:02d}.png"))
        sheet.paste(sl.resize((480, 270)), ((i % 4) * 480, (i // 4) * 270))
    sheet.save(os.path.join(prev, "sheet.png"))
    os.remove(full)
    print(f"preview: {prev}/NN.png and sheet.png")


def run(build, doc_type, css=CSS, usage=__doc__):
    """Command line of a deck's HTML script: <build_deck.py> <out_dir> [diagram_dir] [--png]."""
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) < 2:
        sys.exit(usage)
    build_script, out_dir = args[0], args[1]
    img_dir = args[2] if len(args) > 2 else os.path.dirname(os.path.abspath(build_script))
    C, T = load_content(build_script)
    os.makedirs(out_dir, exist_ok=True)
    slides, order, sections = assemble(build(C, T, img_dir, out_dir), C, doc_type)
    write(out_dir, slides, order, sections, f'{C["project"]} {doc_type.lower()}', css)
    ok = check(slides)
    print(f"{len(order)} slides → {out_dir}" + ("" if ok else "  (fix the ⚠ lines)"))
    if "--png" in sys.argv:
        render(out_dir, len(order))
    sys.exit(0 if ok else 1)
