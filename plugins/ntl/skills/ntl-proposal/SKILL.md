---
name: ntl-proposal
description: Make or revise an NTL Software proposal deck (.pptx) in NTL style for a PO, customer or manager - context and current architecture, challenges, solution architecture and key technical points, roadmap with team and effort, infrastructure cost, assumptions and risks. Use for requests such as "make a proposal", "proposal deck", "proposal slides for the PO", "soạn proposal", "làm slide đề xuất", "làm deck proposal theo style NTL", "deck cho PO", "cập nhật proposal", "lên version proposal", or when an estimate or design must be turned into slides for a customer. Also for the build-or-buy analysis before such a proposal (requirements, existing products rated against them, conclusion), as slides or an analysis workbook, for requests such as "build or buy", "phân tích build or buy", "so sánh sản phẩm có sẵn", "đánh giá sản phẩm hiện có", "workbook phân tích".
---

# NTL proposal deck

A short, visual proposal deck in the NTL house style. This skill decides **what** the proposal says (structure, estimates, cost, wording, analysis); the slides skill decides **how** the deck is built and checked.

## Paths

- `SKILL_DIR`: the folder containing this `SKILL.md`.
- `NTL_STYLE`: `SKILL_DIR/../ntl-style` (the ntl-style plugin, installed next to this skill): shared style in `NTL_STYLE/references/`, logos and fonts in `NTL_STYLE/assets/`, tools in `NTL_STYLE/scripts/`.
- `SLIDES`: `SKILL_DIR/../ntl-slides` (the ntl-slides plugin, installed next to this skill): read its `SKILL.md` before building. Its example decks are the 2 proposal decks below (fictional content) and its `references/layouts.md` names the layouts used in `structure.md`.

## Inputs

Ask for what is missing (question tool if the agent has one, otherwise chat) and echo the answers back before building:

- project name and the reader (PO, customer executive, …), language (default English);
- version (ask whether earlier versions exist), month/year for the cover;
- output folder; never guess it;
- source material: estimate workbook, architecture notes, diagrams, cost sheet. Numbers come from these sources, never invented;
- deck type: technical change (default) or new system, build or buy; for build or buy also the customer's workflow document (the source of the requirements), the tools they already use and which edition, and the products they have mentioned;
- companion formats wanted besides the .pptx: estimate workbook, analysis workbook (build or buy), HTML slides, UI prototype; or the analysis workbook alone.

## Routes

| Request | Read | Start from |
|---|---|---|
| Proposal deck, technical change | `references/structure.md`, `references/estimate-and-cost.md`, `references/wording.md` | `SLIDES/examples/proposal_deck.py` |
| Proposal deck, new system, build or buy | the 3 above + `references/analysis.md` | `SLIDES/examples/build_or_buy_deck.py` |
| Analysis workbook (with the deck or alone) | `references/analysis.md`, `references/wording.md`, `NTL_STYLE/references/xlsx.md` | — |
| Estimate workbook | `references/estimate-and-cost.md`, `NTL_STYLE/references/xlsx.md` | — |
| HTML slides of the deck | `SLIDES/references/html-from-pptx.md` | `SLIDES/examples/build_or_buy_html.py` |
| UI prototype | `references/estimate-and-cost.md` § Web app effort | — |

Every route also reads `NTL_STYLE/references/brand.md`, `NTL_STYLE/references/writing.md` and the language file of each language delivered (`writing-en.md`, `writing-ja.md`, `writing-vi.md`).

## Workflow (deck)

1. **Outline** the slides from `structure.md` (title + one-line message each) and show it to the user when the request is new; keep to the slide budgets.
2. **Build** as in `SLIDES/references/pptx-deck.md` with the layouts of `SLIDES/references/layouts.md`: copy the example of the route to the work folder as `build_deck.py`, replace the CONTENT block, build, render and look at every slide.
3. **Cross-check numbers**: summary stats = phase cards = roadmap total = cost slide = source workbook; weeks agree between phase cards, Gantt and the cost along the roadmap; agenda pages and `N / total` match the slides; then the checks of `pptx-deck.md`.
4. **Check the text** of every built file and language version (deck, workbooks, HTML version) as in `writing.md` § Self-review before delivery: `python3 NTL_STYLE/scripts/check_text.py <files…> --ban bid --ban tender` plus the names that must not appear; fix every error, then read the text once more as the PO.
5. **Name and deliver**: `<Project_Words_In_Title_Case>_Proposal_v<X.Y>.pptx` in the output folder, with the companion files named as in `wording.md` § Deliverables. Report the path, the version, what was checked (and what was not).

## Companion formats

- One content source: the CONTENT block of `build_deck.py`. The HTML slides are generated from it (`SLIDES/references/html-from-pptx.md`), never typed a second time.
- An analysis workbook follows `analysis.md`; one build script writes every language version from the same ratings, and the deck's Analysis slides use the same marks and wording.
- A UI prototype shows every page of the scope, sign-in and settings included, grouped by phase with the same phase names and weeks as the deck.
- After a change, update every companion in the same round and say which were updated.

## Revisions

Edit the CONTENT block of `build_deck.py`, never the .pptx. Apply wording decisions everywhere they occur (deck and companion workbook), bump the version only when the user asks for a new version, and re-run steps 2–5.
