---
name: proposal
description: Make or revise an NTL Software proposal deck (.pptx) in NTL style for a PO, customer or manager - context and current architecture, challenges, solution architecture and key technical points, roadmap with team and effort, infrastructure cost, assumptions and risks. Use for requests such as "make a proposal", "proposal deck", "proposal slides for the PO", "soạn proposal", "làm slide đề xuất", "làm deck proposal theo style NTL", "deck cho PO", "cập nhật proposal", "lên version proposal", or when an estimate or design must be turned into slides for a customer. Also for the build-or-buy analysis before such a proposal (requirements, existing products rated against them, conclusion), as slides or an analysis workbook: "build or buy", "phân tích build or buy", "so sánh sản phẩm có sẵn", "đánh giá sản phẩm hiện có", "workbook phân tích".
---

# NTL proposal deck

A short, visual proposal deck in the NTL house style, built as a real .pptx with a script so it can be rebuilt after every review round.

## Paths

- `SKILL_DIR`: the folder containing this `SKILL.md`.
- `PLUGIN`: `SKILL_DIR/../..` (the plugin root): shared style in `PLUGIN/references/`, logos and fonts in `PLUGIN/assets/`, tools in `PLUGIN/scripts/`.

## Workflow

1. **Inputs.** Ask for what is missing (question tool if the agent has one, otherwise chat) and echo the answers back before building:
   - project name and the reader (PO, customer executive, …), language (default English);
   - version (ask whether earlier versions exist), month/year for the cover;
   - output folder; never guess it;
   - source material: estimate workbook, architecture notes, diagrams, cost sheet. Numbers come from these sources, never invented;
   - deck type: technical change (default structure) or new system, build or buy (variant in `structure.md`); for build or buy also the customer's workflow document (the source of the requirements), the tools they already use and which edition, and the products they have mentioned;
   - companion formats wanted besides the .pptx: estimate workbook, analysis workbook (build or buy), HTML slides, UI prototype; or the analysis workbook alone.
2. **Read** `PLUGIN/references/brand.md`, `PLUGIN/references/writing.md`, `PLUGIN/references/pptx.md`, then `references/structure.md` and `references/decisions.md`; for build or buy also `references/analysis.md`, and `PLUGIN/references/xlsx.md` for any workbook.
3. **Outline** the slides from `structure.md` (title + one-line message each) and show it to the user when the request is new; keep to the slide budgets.
4. **Setup** Python once as in `pptx.md` (`setup_python.sh`, after telling the user it downloads the python-pptx package, if it is not installed).
5. **Build script.** Copy `examples/proposal_deck.py` (default structure) or `examples/build_or_buy_deck.py` (build-or-buy variant) to the work folder as `build_deck.py`, set `NTL_PLUGIN` or keep the relative `PLUGIN` path, and replace the CONTENT block. Diagrams: SVG per `PLUGIN/references/diagrams.md`, placed with `d.diagram` (SVG over a 3× PNG from `preview_svg.py`).
6. **Build and check.** Build, render with `render.sh`, look at every slide, fix, rebuild. Run the validator if available.
7. **Cross-check numbers**: summary stats = phase cards = roadmap total = cost slide = source workbook; weeks agree between phase cards, Gantt and the cost along the roadmap; agenda pages and `N / total` match the slides. Search the text for number words under 10 (`\b(one|two|three|four|five|six|seven|eight|nine)\b`) and for internal names (people, internal tools, teams).
8. **Name and deliver**: `<Project_Words_In_Title_Case>_Proposal_v<X.Y>.pptx` in the output folder. Report the path, the version, what was checked (and what was not, e.g. charts not visible in Keynote).

## Companion formats

- Keep one content source: the CONTENT block of `build_deck.py`. Generate the HTML slides from it with a script rather than editing numbers by hand in two places: copy `examples/html_slides.py` (with `examples/html_slides.css`) next to `build_deck.py` and adapt its `build()` to the slides of the deck. `python3 html_slides.py build_deck.py <out_dir> [diagram_dir] --png` writes one HTML file per slide, `deck.css`, `deck.json` and a preview, and stops on the problems below.
- Result marks are the characters 〇 △ ✕ in the HTML too, in the same colours and with the same size per mark as the .pptx (`ntl.MARK_SCALE`, △ larger). A viewer that allows only text in `<table>` cells gets mark tables as one CSS grid per row (`.gt .r`), each mark a `<p>` straight in its cell with no wrapper element; the legend under the table is written the same way.
- The HTML slides look like the .pptx: Verdana first (DejaVu Sans as the fallback, same metrics), content titles sized with `ntl.title_size` as in the .pptx (px = 2 × pt on a 1920 px slide), the same highlighted row (`d.table(..., pick=i)`) and the same Gantt labels. After both are built, put each .pptx slide next to its HTML slide and look at every pair.
- Keep every source (build script, HTML slides, prototype pages, generator scripts) in the output folder, not a temporary folder that may be cleared.
- Before publishing HTML, check that every tag is closed once (a stray `</div>` can make a slide unreadable in the viewer) and that a slide stays within the viewer's element limit (200 in the claude.ai slides viewer); `html_slides.py` checks both. Look at the published slides in the viewer as well, not only the local preview.
- An analysis workbook follows `references/analysis.md` (requirements → products rated against them → conclusion; decision sheets for the PO, detail sheets for reference) and `PLUGIN/references/xlsx.md`; one build script writes every language version from the same ratings. The deck's Analysis slides use the same marks and wording.
- A UI prototype shows every page of the scope, sign-in and settings included, grouped by phase with the same phase names and weeks as the deck.

## Revisions

Edit the CONTENT block of `build_deck.py`, never the .pptx. Apply wording decisions everywhere they occur (deck and companion workbook), bump the version only when the user asks for a new version, and re-run steps 6–8.
