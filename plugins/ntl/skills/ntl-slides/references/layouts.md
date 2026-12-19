# Slide layouts (settled in review; apply unless the user says otherwise)

The layouts of NTL decks, taken from the proposal decks that went through the most review rounds. Each has a working example: **B** = `examples/build_or_buy_deck.py` (19 slides, the most refined geometry; HTML version in `examples/build_or_buy_html.py`), **P** = `examples/proposal_deck.py` (11 slides). Copy the code of the slide, not only the idea; when the 2 examples differ, B is the newer one.

## Deck rules

- One message per slide; the title says it ("Analysis 4/6: only a new platform meets all 6 requirements"). Slides of a set carry their position: "Challenges 1/2: …", "Q&A 1/4: …".
- Sections (`d.content(section, title)`) are the agenda entries, the pptx sections and the HTML sections; keep them to 5–7 short names ("Problems", "Analysis", "Solution", "Plan and cost", "Assumptions and risks").
- The calling skill sets the slide list and the budgets (e.g. the proposal's `structure.md`). Optional slides (About NTL with facts from `brand.md`, team, references) only when asked or clearly needed; no "Decisions needed" or "Next steps" slide unless the user asks.
- Text sizes on content slides: titles from `d.content`, card titles `pt(20–26)`, body `pt(15–21)`, muted notes `pt(14–16)`; never below `pt(12)` (HTML: 17 px on 1280, 26 px on 1920). Use the larger size when the slide has room (`pptx-deck.md` § Writing each slide).

## Layouts

| Layout | Use | Content rules | .pptx | HTML (`ntl_html_slides`) | Example |
|---|---|---|---|---|---|
| Cover | first slide | Kicker `NTL SOFTWARE · <DOC TYPE>`, name in title case, one-line subtitle ("From X to Y: challenges, solution, roadmap and cost"), `Version X.Y · MM/YYYY` | `d.cover` | automatic | B1, P1 |
| Agenda | second slide | Numbered sections with their start page; recheck the pages after every change | `d.agenda` | automatic | B2, P2 |
| Summary | the whole deck on 1 slide | 3 cards (label + 1–2 lines; the 3rd, the ask or proposal, with the orange bar) over 3 big stats (value with unit + muted label, e.g. effort, time, cost) | `d.card` ×3, `d.stats` | `cards(.., hot=(2,), cls="sum")` + `stats` | B3, P3 |
| Diagram + numbered points | current or target architecture, a flow | Diagram left (≈ 8.2–8.4 in wide, height matching the SVG), 4–5 numbered points right (navy for the current state, orange for the new one); a note under it when needed ("Scales without redesign: …") | `d.diagram`, `d.numbered(.., step=1.0)`, `d.box(.., "note")` | `split` + `diagram` + `steps(hot=..)` | B4, B12, B13, P4, P7 |
| Fact table | what is used → the issue; requirement / why / current state; options | Navy header, bold first column, 2–4 columns; a muted source line with its date under it | `d.table`, `d.txt(.., color=muted)` | `table` + `<p class="src">` | B5, B6, P5 |
| Mark table (matrix) | options or products × requirements, measured results | Bare 〇 △ ✕ per cell (or mark + 2–5 word reason), legend under the table, the recommended row highlighted, short column labels defined in a muted note, the basis of the comparison stated once; a missing value reads "Not measured" or "–", never empty; cost columns carry numbers only | `d.table(.., pick=i)`, `d.mark_legend` | `grid(.., pick=i)` + `legend()` | B7, B8, B9 |
| Two cards | watch-outs; assumptions / risks | 2 cards side by side, ≤ 6 bullets each; risks as a bold risk line + an orange "→ mitigation" line; the card that needs attention has the orange bar | `d.card` ×2, `d.bullets` | `cards cols2` | B18, P6, P11 |
| Card grid | how each challenge or requirement is met | 6 cards (2 rows × 3), numbered circle + bold label + 1 line; second row orange when it is the new part | `d.card`, `d.oval`, `d.txt` | `cards cols3 pts` | B14, P8 |
| Option cards | strengths and weaknesses of the closest options | 3–4 cards, "+ strength" / "− weakness" lines, the recommended option with the orange bar | `d.card` ×4 | `cards cols4` with `.pl` / `.mi` | B10 |
| Numbered argument | why the recommendation | 4–5 numbered statements, bold line + 1 line of support; the last (the conclusion) orange | `d.oval` + `d.txt` | `steps(big=True, hot_last=True)` | B11 |
| Phase cards | what each phase delivers and achieves | 1 card per phase: name, "W1–W6 · 50 MD" muted, "Delivers" (outputs) and "Outcome for <reader>" (what changes for them); the first phase (MVP) orange; an optional phase says "optional" | `d.card` ×3 | `cards cols3 phs` | B15 |
| Plan | timeline, team and effort | Gantt in 2- or 4-week blocks with a line per week, team and MD per row; the go-live or last milestone orange, an extra or optional row in the lighter colour; total in an orange callout ("Total effort: …"); 1 muted line on what is included and excluded and "W = week from kick-off" | `d.gantt`, `d.box(.., "callout")`, `d.txt` | `gantt` + `callout` | B16, P9 |
| Cost | running cost | Table left (items or environments, the total row bold, one currency, symbol on every value); "Reference cost: …" muted line; a note with the cost along the plan; exclusions in an orange callout; native bar chart right with a currency number format | `d.table`, `d.box`, `d.bar_chart(fmt=..)` | `table` + `bars` | B17, P10 |
| Sources | appendix | Finding / source, each with the date it was checked | `d.table` | `table(.., cls="sm")` | B19 |
| Evidence (optional) | figures from live data | The only slide with production figures (counts, ratios, durations), with the date of the query; other slides use qualitative wording ("baseline measured in W1–W4") | `d.table` or `d.stats` | `table` / `stats` | — |
| Q&A (optional) | questions the reader already asked | 1 slide per group of questions ("Q&A 1/4: long-term quality and operations load"); check that every question is answered | Two cards or Fact table | as the layout used | — |

## Diagrams and marks

- Diagrams are high level: one box per service or group, labelled arrows, the new or risky part in orange, breaks in the current flow in orange. Draw them per [`diagrams.md`](../../ntl-style/references/diagrams.md); place them as in [`pptx.md`](../../ntl-style/references/pptx.md) § Diagrams in decks.
- Result marks are the characters 〇 △ ✕ (never drawn shapes or ○ ×), coloured by `d.table` and sized per mark (`ntl.MARK_SCALE`); the legend is written by `d.mark_legend` with the words the calling skill gives ("〇 positive · △ neutral · ✕ negative" by default). Judge each cell on its own: a result with a warning is △ or ✕, not 〇.
