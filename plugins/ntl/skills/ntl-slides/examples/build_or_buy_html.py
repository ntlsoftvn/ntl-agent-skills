"""HTML slide version of the build-or-buy example deck, generated from the CONTENT block of its build script
with NTL_STYLE/scripts/ntl_html_slides.py (cover, titles, footer, agenda, checks and preview come from there).
    python3 build_or_buy_html.py build_or_buy_deck.py <out_dir> [diagram_dir] [--png]
Copy it next to build_deck.py and adapt build() to the slides of the deck: one tuple per slide, in the order of the .pptx.
All content is the fictional sample text of build_or_buy_deck.py.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NTL_STYLE = os.environ.get("NTL_STYLE") or next(
    p for p in (os.path.abspath(os.path.join(HERE, "..", "..", "ntl-style")), os.path.abspath(os.path.join(HERE, "..", "ntl-style")))
    if os.path.exists(os.path.join(p, "scripts", "ntl_deck.py")))
sys.path.insert(0, os.path.join(NTL_STYLE, "scripts"))
import ntl_deck as ntl  # noqa: E402
import ntl_html_slides as hs  # noqa: E402
from ntl_html_slides import bars, cards, diagram, e, gantt, grid, legend, stats, steps, table  # noqa: E402


def build(C, T, img_dir, out_dir):
    reader = T["reader"]
    S = []  # (id, section, title or None, body)

    S.append(("cover", "Intro", None, None))
    S.append(("agenda", "Intro", "Agenda", None))
    S.append(("summary", "Summary", "Summary", cards(C["summary"], 3, hot=(2,), cls="sum") + stats(C["stats"])))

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
    cs = []
    for t, top, items in C["close"]:
        ps = "".join(f'<p class="{"pl" if it.startswith("+") else "mi"}">{e(it)}</p>' for it in items)
        cs.append(f'<div class="card{" hot" if top == ntl.H["orange"] else ""}"><h3>{e(t)}</h3>{ps}</div>')
    S.append(("closest", "Analysis", T["analysis5"], f'<div class="cards cols4">{"".join(cs)}</div>'))
    S.append(("why", "Analysis", T["why"], steps(C["evidence"], big=True, hot_last=True)))

    S.append(("solution", "Solution", T["solution1"],
              f'<div class="split">{diagram("target", img_dir, out_dir)}<div class="side">{steps(C["solution"], hot=True)}</div></div>'))
    S.append(("platform", "Solution", T["solution2"],
              f'<div class="split">{diagram("platform", img_dir, out_dir)}<div class="side">{steps(C["platform"], hot=True)}</div></div>'))
    pts = "".join(f'<div class="card{" hot" if i >= 3 else ""}"><h3><span class="dot sm">{i + 1}</span>{e(t)}</h3><p>{e(b)}</p></div>'
                    for i, (t, b) in enumerate(C["points"]))
    S.append(("points", "Solution", "Solution: key technical points", f'<div class="cards cols3 pts">{pts}</div>'))

    cs = []
    for t, when, top, outs, wins in C["outcomes"]:
        cs.append(f'<div class="card{" hot" if top == ntl.H["orange"] else ""}"><h3>{e(t)}</h3><p class="when">{e(when)}</p>'
                     f'<p class="phl">Delivers</p><ul>{"".join(f"<li>{e(o)}</li>" for o in outs)}</ul>'
                     f'<p class="phl o">Outcome for {e(reader)}</p><ul>{"".join(f"<li>{e(w)}</li>" for w in wins)}</ul></div>')
    S.append(("phases", "Plan and cost", "Plan: what each phase delivers and achieves", f'<div class="cards cols3 phs">{"".join(cs)}</div>'))

    S.append(("plan", "Plan and cost", T["roadmap"],
              gantt(C["phases"], weeks=10, block=2) + f'<div class="callout"><p><b>Total effort:</b> {e(C["total"])}</p></div>'
              f'<p class="src">{e(C["total_note"])}</p>'))

    *items, total = C["cost"]
    trs = "".join(f'<tr><td class="k">{e(a)}</td><td>{e(b)}</td></tr>' for a, b in items)
    trs += f'<tr><td class="k">{e(total[0])}</td><td><b>{e(total[1])}</b></td></tr>'
    S.append(("cost", "Plan and cost", T["cost"],
              f'<div class="split"><div style="width:860px;flex-shrink:0"><table class="sm"><tr><th>Item</th><th style="width:220px">Per month</th></tr>{trs}</table>'
              f'<p class="src"><b class="o">Reference cost:</b> {e(C["cost_note"])}</p>'
              f'<div class="note"><p><b>Along the plan</b><br>{"<br>".join(e(x) for x in C["cost_plan"])}</p></div></div>'
              f'<div style="flex:1"><p class="ctitle">Cost breakdown (per month)</p>{bars(C["chart"]["labels"], C["chart"]["values"], "${}")}'
              f'<div class="callout"><p><b>Excluded:</b> {e(C["cost_excl"])}</p></div></div></div>'))

    risks = "".join(f'<p class="rk"><b>{e(r)}</b><br><span>→ {e(m)}</span></p>' for r, m in C["risks"])
    S.append(("risks", "Assumptions and risks", "Assumptions and key risks",
              f'<div class="cards cols2"><div class="card tall"><h3>Assumptions</h3><ul>{"".join(f"<li>{e(a)}</li>" for a in C["assumptions"])}</ul></div>'
              f'<div class="card hot tall"><h3>Technical risks → mitigation</h3>{risks}</div></div>'))
    S.append(("appendix", "Appendix", T["appendix"], table(["Finding", "Source"], C["appendix"], (700,), "sm")))
    return S


if __name__ == "__main__":
    hs.run(build, doc_type="Proposal", usage=__doc__)
