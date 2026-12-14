"""HTML slide version of the build-or-buy example deck, generated from the CONTENT block of its build script.
    python3 html_slides.py <build_deck.py> <out_dir> [diagram_dir] [--png]
Reads C and TITLES from the CONTENT block (never a second copy of the numbers) and writes:
    out_dir/deck.css, out_dir/slides/<id>.html (one <section> per slide), out_dir/deck.json (order, sections),
    out_dir/img/ (logo, diagram PNGs), out_dir/index.html (all slides with the DejaVu fonts, for a local check).
Result marks ○ △ × are drawn as inline SVG, never typed: glyphs differ per font and viewer. A slide viewer that allows
only text in <table> cells gets mark tables as one CSS grid per row (.gt .r) with each SVG straight in its cell: no
wrapper per mark (keeps a 9-column matrix under 200 elements) and no SVG sized from its cell (the claude.ai viewer
draws those at the top left). Titles use ntl.title_size, as in the .pptx; text is Verdana first, as in the .pptx.
--png renders index.html with Chrome headless into out_dir/preview/ (one PNG per slide and a contact sheet with Pillow).
Every slide is checked: tags closed once, at most 200 elements, no mark typed as a character.
All content is the fictional sample text of build_or_buy_deck.py.
"""
import html
import json
import os
import re
import shutil
import subprocess
import sys
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
PLUGIN = os.environ.get("NTL_PLUGIN") or next(
    p for p in (os.path.abspath(os.path.join(HERE, "..", "..", "..")), os.path.abspath(os.path.join(HERE, "..", "common")))
    if os.path.exists(os.path.join(p, "scripts", "ntl_deck.py")))
sys.path.insert(0, os.path.join(PLUGIN, "scripts"))
import ntl_deck as ntl  # noqa: E402

H = {k: "#" + v for k, v in ntl.H.items()}
MARK = {"○": "positive", "△": "neutral", "×": "negative"}
MAX_ELEMENTS = 200


def load_content(build_script):
    src = open(build_script, encoding="utf-8").read()
    m = re.search(r"^# =+ CONTENT =+\n(.*?)^# =+\n", src, re.S | re.M)
    if not m:
        sys.exit(f"No CONTENT block in {build_script}")
    ns = {"H": ntl.H}
    exec(m.group(1), ns)
    return ns["C"], ns["TITLES"]


def e(text):
    return html.escape(str(text), quote=False)


def mark(kind, px=28):
    label = MARK[kind]
    col = H[label]
    if kind == "○":
        body = f'<circle cx="14" cy="14" r="10" fill="none" stroke="{col}" stroke-width="2.5"/>'
    elif kind == "△":
        body = f'<path d="M14 3.5 L25.5 23.5 L2.5 23.5 Z" fill="none" stroke="{col}" stroke-width="2.5" stroke-linejoin="round"/>'
    else:
        body = f'<path d="M6 6 L22 22 M22 6 L6 22" fill="none" stroke="{col}" stroke-width="2.5" stroke-linecap="round"/>'
    return f'<svg aria-label="{label}" width="{px}" height="{px}" viewBox="0 0 28 28">{body}</svg>'


def legend(extra=""):
    items = "".join(f'<div class="li">{mark(k, 24)}<p>{MARK[k]}</p></div>' for k in MARK)
    return f'<div class="lg">{items}{extra}</div>'


def grid(head, rows, cols, pick=None, left=(0,)):
    """Table as rows of CSS grids: a cell that is exactly ○, △ or × becomes a drawn mark, with no wrapper element."""
    def row(cells, cls):
        out = []
        for j, v in enumerate(cells):
            if v in MARK and cls != "r h":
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
    out = []
    for i, (t, body) in enumerate(items):
        dot = "dot hot" if hot or (hot_last and i == len(items) - 1) else "dot"
        out.append(f'<div class="step"><p class="{dot}">{i + 1}</p><div><h3>{e(t)}</h3><p>{e(body)}</p></div></div>')
    return f'<div class="steps{" big" if big else ""}">{"".join(out)}</div>'


def diagram(name, img_dir, out_dir):
    png = os.path.join(img_dir, name + ".png")
    if os.path.exists(png):
        os.makedirs(os.path.join(out_dir, "img"), exist_ok=True)
        shutil.copy(png, os.path.join(out_dir, "img", name + ".png"))
        return f'<img class="dg" src="img/{name}.png" alt="{name} diagram">'
    return f'<div class="dg ph"><p>{name}.svg</p></div>'


def build(C, T, img_dir, out_dir):
    reader = T["reader"]
    S = []  # (id, section, title or None, body)

    S.append(("cover", "Intro", None, None))
    S.append(("agenda", "Intro", "Agenda", None))
    cards = "".join(f'<div class="card{" hot" if i == 2 else ""}"><h3>{e(t)}</h3><p>{e(b)}</p></div>'
                    for i, (t, b) in enumerate(C["summary"]))
    stats = "".join(f'<div class="stat"><p class="num">{e(n)}</p><p class="lbl">{e(lab)}</p></div>' for n, lab in C["stats"])
    S.append(("summary", "Summary", "Summary", f'<div class="cards cols3 sum">{cards}</div><div class="stats">{stats}</div>'))

    S.append(("current", "Problems", T["problems1"],
              f'<div class="split">{diagram("current", img_dir, out_dir)}<div class="side">{steps(C["current"])}</div></div>'))
    S.append(("needs", "Problems", T["problems2"],
              table(["Requirement", "Why it matters", "Current state"], C["needs"], (440, None, 440))
              + f'<p class="src">{e(T["problems2_note"])}</p>'))

    S.append(("options", "Analysis", T["analysis1"], table(["Key", "Option", "Approach"], C["options"], (90, None, 300))))
    lead, rest = T["analysis2_note"]
    S.append(("extend", "Analysis", T["analysis2"],
              grid(T["analysis2_head"], C["extend"], "420px 130px 1fr", left=(0, 2)) + legend()
              + f'<div class="note"><p><b>{e(lead)}</b>{e(rest)}</p></div>'))
    n = len(C["products_head"])
    S.append(("products", "Analysis", T["analysis3"],
              grid(C["products_head"], C["products"], f"340px repeat({n - 2}, 1fr) 280px", left=(0, n - 1))
              + legend() + '<p class="src">Vendor pages checked 12/2026 (Appendix).</p>'))
    S.append(("matrix", "Analysis", T["analysis4"],
              grid(C["matrix_head"], C["matrix"], f"330px repeat({len(C['matrix_head']) - 1}, 1fr)", pick=len(C["matrix"]) - 1)
              + legend() + '<p class="src">Same basis for every option: 40 buildings, 120 users by year 2; licence and running '
              'cost over 3 years<br>Upkeep: low licence or maintenance effort · Fast start: usable with little or no development</p>'))
    cards = []
    for t, top, items in C["close"]:
        ps = "".join(f'<p class="{"pl" if it.startswith("+") else "mi"}">{e(it)}</p>' for it in items)
        cards.append(f'<div class="card{" hot" if top == ntl.H["orange"] else ""}"><h3>{e(t)}</h3>{ps}</div>')
    S.append(("closest", "Analysis", T["analysis5"], f'<div class="cards cols4">{"".join(cards)}</div>'))
    S.append(("why", "Analysis", T["why"], steps(C["evidence"], big=True, hot_last=True)))

    S.append(("solution", "Solution", T["solution1"],
              f'<div class="split">{diagram("target", img_dir, out_dir)}<div class="side">{steps(C["solution"], hot=True)}</div></div>'))
    S.append(("platform", "Solution", T["solution2"],
              f'<div class="split">{diagram("platform", img_dir, out_dir)}<div class="side">{steps(C["platform"], hot=True)}</div></div>'))
    cards = "".join(f'<div class="card{" hot" if i >= 3 else ""}"><h3><span class="dot sm">{i + 1}</span>{e(t)}</h3><p>{e(b)}</p></div>'
                    for i, (t, b) in enumerate(C["points"]))
    S.append(("points", "Solution", "Solution: key technical points", f'<div class="cards cols3 pts">{cards}</div>'))

    cards = []
    for t, when, top, outs, wins in C["outcomes"]:
        cards.append(f'<div class="card{" hot" if top == ntl.H["orange"] else ""}"><h3>{e(t)}</h3><p class="when">{e(when)}</p>'
                     f'<p class="phl">Delivers</p><ul>{"".join(f"<li>{e(o)}</li>" for o in outs)}</ul>'
                     f'<p class="phl o">Outcome for {e(reader)}</p><ul>{"".join(f"<li>{e(w)}</li>" for w in wins)}</ul></div>')
    S.append(("phases", "Plan and cost", "Plan: what each phase delivers and achieves", f'<div class="cards cols3 phs">{"".join(cards)}</div>'))

    weeks, block = 10, 2
    labels = "".join(f'<span style="width:{100 * block / weeks:.0f}%">W{w}</span>' for w in range(1, weeks + 1, block))
    rows = [f'<div class="grow ghead"><p class="gname">Phase</p><p class="gteam">Team</p><div class="gtrack hd">{labels}</div><p class="gmd">MD</p></div>']
    for ph in C["phases"]:
        name, team, w0, w1, md = ph[:5]
        col = ph[5] if len(ph) > 5 and ph[5] else ntl.H["navy2"]
        col = "#F9B98F" if len(ph) > 6 and ph[6] else "#" + col
        opt = " opt" if len(ph) > 6 and ph[6] else ""
        rows.append(f'<div class="grow{opt}"><p class="gname">{e(name)}</p><p class="gteam">{e(team)}</p><div class="gtrack">'
                    f'<div style="width:{100 * (w0 - 1) / weeks:.2f}%"></div><div class="gbar" style="width:{100 * (w1 - w0 + 1) / weeks:.2f}%;background:{col}"></div>'
                    f'</div><p class="gmd">{md}</p></div>')
    S.append(("plan", "Plan and cost", T["roadmap"],
              f'<div class="gantt">{"".join(rows)}</div><div class="callout"><p><b>Total effort:</b> {e(C["total"])}</p></div>'
              f'<p class="src">{e(C["total_note"])}</p>'))

    *items, total = C["cost"]
    trs = "".join(f'<tr><td class="k">{e(a)}</td><td>{e(b)}</td></tr>' for a, b in items)
    trs += f'<tr><td class="k">{e(total[0])}</td><td><b>{e(total[1])}</b></td></tr>'
    peak = max(C["chart"]["values"])
    bars = "".join(f'<div class="bar"><p class="lab">{e(lab)}</p><div class="fill" style="width:{520 * v / peak:.0f}px"></div><p>${v}</p></div>'
                   for lab, v in zip(C["chart"]["labels"], C["chart"]["values"]))
    S.append(("cost", "Plan and cost", T["cost"],
              f'<div class="split"><div style="width:860px;flex-shrink:0"><table class="sm"><tr><th>Item</th><th style="width:220px">Per month</th></tr>{trs}</table>'
              f'<p class="src"><b class="o">Reference cost:</b> {e(C["cost_note"])}</p>'
              f'<div class="note"><p><b>Along the plan</b><br>{"<br>".join(e(x) for x in C["cost_plan"])}</p></div></div>'
              f'<div style="flex:1"><p class="ctitle">Cost breakdown (per month)</p><div class="bars">{bars}</div>'
              f'<div class="callout"><p><b>Excluded:</b> {e(C["cost_excl"])}</p></div></div></div>'))

    risks = "".join(f'<p class="rk"><b>{e(r)}</b><br><span>→ {e(m)}</span></p>' for r, m in C["risks"])
    S.append(("risks", "Assumptions and risks", "Assumptions and key risks",
              f'<div class="cards cols2"><div class="card tall"><h3>Assumptions</h3><ul>{"".join(f"<li>{e(a)}</li>" for a in C["assumptions"])}</ul></div>'
              f'<div class="card hot tall"><h3>Technical risks → mitigation</h3>{risks}</div></div>'))
    S.append(("appendix", "Appendix", T["appendix"], table(["Finding", "Source"], C["appendix"], (700,), "sm")))

    total_n = len(S)
    starts = {}
    for i, (_, sec, _, _) in enumerate(S, 1):
        starts.setdefault(sec, i)
    ag = "".join(f'<div class="ag"><span class="agn">{k:02d}</span><span class="agt">{e(sec)}</span><span class="agp">p. {p}</span></div>'
                 for k, (sec, p) in enumerate(((s, p) for s, p in starts.items() if s != "Intro"), 1))

    foot = f'<p>NTL Software · {e(C["project"])} · Proposal</p>'
    slides = {}
    for i, (sid, sec, title, body) in enumerate(S, 1):
        if sid == "cover":
            slides[sid] = (
                '<section id="cover" class="cover">\n'
                '<svg class="tri1" viewBox="0 0 620 600" preserveAspectRatio="none" aria-hidden="true"><polygon points="0,0 620,0 620,600" fill="#F16D22"/></svg>'
                '<svg class="tri2" viewBox="0 0 520 480" preserveAspectRatio="none" aria-hidden="true"><polygon points="520,0 520,480 0,480" fill="#3B5690"/></svg>\n'
                '<img class="logo" src="img/logo-white.png" alt="NTL Software">\n'
                '<p class="kicker">NTL SOFTWARE · PROPOSAL</p>\n'
                f'<h1>{e(C["project"])}</h1>\n<div class="crule"></div>\n<p class="sub">{e(C["subtitle"])}</p>\n'
                f'<p class="ver"><b>Version {e(C["version"])}</b> · {e(C["date"])}</p>\n</section>\n')
            continue
        if sid == "agenda":
            body = f'<div class="agenda">{ag}</div>'
        size = 2 * ntl.title_size(title)
        h2 = f'<h2 style="font-size:{size:g}px">' if size < 2 * ntl.TITLE_PT else "<h2>"
        slides[sid] = (f'<section id="{sid}">\n{h2}{e(title)}</h2>\n<div class="rule"></div>\n{body}\n'
                       f'<div class="foot">{foot}<p class="pg">{i} / {total_n}</p></div>\n</section>\n')

    sections, order = {}, [s[0] for s in S]
    for sid, sec, _, _ in S:
        key = "Intro" if sec in ("Intro", "Summary") else sec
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
        bad = set(data) & (set(MARK) | {"✕", "✗", "◯"})
        if bad:
            self.errors.append("mark typed as text: " + "".join(sorted(bad)))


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


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) < 2:
        sys.exit(__doc__)
    build_script, out_dir = args[0], args[1]
    img_dir = args[2] if len(args) > 2 else os.path.dirname(os.path.abspath(build_script))
    C, T = load_content(build_script)
    os.makedirs(os.path.join(out_dir, "slides"), exist_ok=True)
    os.makedirs(os.path.join(out_dir, "img"), exist_ok=True)
    shutil.copy(os.path.join(PLUGIN, "assets", "logo-white.png"), os.path.join(out_dir, "img", "logo-white.png"))
    slides, order, sections = build(C, T, img_dir, out_dir)
    for sid, h in slides.items():
        open(os.path.join(out_dir, "slides", sid + ".html"), "w", encoding="utf-8").write(h)
    shutil.copy(os.path.join(HERE, "html_slides.css"), os.path.join(out_dir, "deck.css"))
    json.dump({"title": C["project"] + " proposal", "order": order, "sections": sections},
              open(os.path.join(out_dir, "deck.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    fonts = os.path.join(PLUGIN, "assets", "fonts")
    face = "".join(f"@font-face{{font-family:'DejaVu Sans';src:url('file://{fonts}/{f}');{s}}}"
                   for f, s in (("DejaVuSans.ttf", ""), ("DejaVuSans-Bold.ttf", "font-weight:700"), ("DejaVuSans-Oblique.ttf", "font-style:italic")))
    page = ("<!DOCTYPE html><html><head><meta charset='utf-8'><link rel='stylesheet' href='deck.css'><style>" + face +
            "body{margin:0}section{width:1920px;height:1080px;position:relative;overflow:hidden;box-sizing:border-box}</style></head><body>\n"
            + "".join(slides[s] for s in order) + "</body></html>\n")
    open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8").write(page)
    ok = check(slides)
    print(f"{len(order)} slides → {out_dir}" + ("" if ok else "  (fix the ⚠ lines)"))
    if "--png" in sys.argv:
        render(out_dir, len(order))
    sys.exit(0 if ok else 1)


def render(out_dir, n):
    sys.path.insert(0, os.path.join(PLUGIN, "scripts"))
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


if __name__ == "__main__":
    main()
