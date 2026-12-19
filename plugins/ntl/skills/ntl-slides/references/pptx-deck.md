# .pptx deck (python-pptx build script)

The library, setup and QA loop are in [`pptx.md`](../../ntl-style/references/pptx.md); this file is the workflow for one deck.

## Workflow

1. **Outline** the slides (title + one-line message + layout from [`layouts.md`](layouts.md) each) and show it to the user when the request is new. A calling skill gives the structure and the slide budgets (e.g. the proposal's `structure.md`).
2. **Setup** Python once as in `pptx.md` (`setup_python.sh`, after telling the user it downloads the python-pptx package, if it is not installed).
3. **Build script.** Copy the example deck closest to the outline (`examples/build_or_buy_deck.py` has every layout) to the work folder as `build_deck.py`, delete the slides you do not need, fix `total` and the agenda, set `NTL_PLUGIN` or keep the relative `NTL_STYLE` path, and replace the CONTENT block. Keep every text and number of the deck in that block (`C`, and `TITLES` for long titles), so the HTML version can read the same block. Diagrams: SVG per [`diagrams.md`](../../ntl-style/references/diagrams.md), placed with `d.diagram` (SVG over a 3× PNG from `preview_svg.py`).
4. **Build and check.** Build, render with `render.sh`, look at every slide, fix, rebuild. Run the validator if available.
5. **Cross-check**: every number that repeats (summary stats, cards, tables, charts, the source workbook) has the same value and rounding; agenda pages and `N / total` match the slides. Then check the text of the built deck: `python3 NTL_STYLE/scripts/check_text.py <deck.pptx> --ban <name>…` (number words, currencies, colloquial and filler words, placeholders, internal names given with `--ban`), and read it once more as in `writing.md` § Self-review before delivery.
6. **Name and deliver**: `<Project_Words_In_Title_Case>_<DocType>_v<X.Y>.pptx` in the output folder (`brand.md` § File names). Keep `build_deck.py` and the diagram sources in the output folder, not a temporary folder that may be cleared.

## Writing each slide

- Title = the message ("Analysis 4/6: only a new platform meets all 6 requirements"), not a teaser. A long title is set smaller so it stays on 1 line; shorten it if it still wraps.
- Cards and points: a bold 2–4 word label + one line. Bullets: ≤ 6 per card, one line each where possible.
- Text fills the slide: when a slide leaves large empty areas, raise the font size or widen the blocks instead of leaving small text in a corner.
- Diagrams and result marks: [`layouts.md`](layouts.md) § Diagrams and marks.
- At most 3 big stats on a slide; native charts only (`d.bar_chart`), never a picture of a chart.
- Every number shown appears in the source data (estimate workbook, cost sheet) with the same value and rounding; when one number changes, update every slide that repeats it (summary stats, cards, titles such as "MVP in 6 weeks", Gantt, callouts, cost along the plan).
- Production figures (counts, ratios, durations queried from live data) appear only on one Evidence slide with the date of the query; titles, stats and the plan use qualitative wording.
- Don't put counts that the next review will change ("5 screens") on slides; name the areas instead.
- One product name for what is built, used the same way on every slide; a part of it is "<Product> · Phase 1: <part>", not a second name.

## Revisions

Edit the CONTENT block of `build_deck.py`, never the .pptx. Apply a wording decision everywhere it occurs (deck, HTML version, companion workbook), bump the version only when the user asks for a new version, and re-run steps 4–6.
