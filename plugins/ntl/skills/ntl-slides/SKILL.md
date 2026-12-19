---
name: ntl-slides
description: Make or revise NTL Software slides in NTL style - .pptx decks built with a script (cover, agenda, cards, tables with 〇 △ ✕ marks, diagrams, Gantt, charts), HTML slide decks for talks and workshops (self-contained HTML + 16:9 PDF), and the HTML version of a .pptx deck for a slide viewer. Other NTL skills (proposal, training) use it to build their slides. Use for requests such as "làm slide", "soạn slide", "làm deck theo style NTL", "slide pptx", "slide HTML", "xuất slide PDF", "bản HTML của deck", "sửa slide", "make slides", "NTL deck", "slide deck in NTL style", "HTML version of the deck".
---

# NTL slides

Slides in the NTL house style, in 3 formats. Each is built from one source by a script, so it can be rebuilt after every review round; the built files are never edited by hand. The layouts and rules come from the proposal decks, the NTL decks reviewed most; the 2 example decks are fictional proposals, and their layouts fit any deck (keep the slides you need, replace the CONTENT block).

## Paths

- `SKILL_DIR`: the folder containing this `SKILL.md`.
- `NTL_STYLE`: `SKILL_DIR/../ntl-style` (the ntl-style plugin, installed next to this skill): shared style in `NTL_STYLE/references/`, logos and fonts in `NTL_STYLE/assets/`, tools in `NTL_STYLE/scripts/`.

## Routes

| Format | When | Read | Start from |
|---|---|---|---|
| .pptx deck | a deck sent to a customer or manager, edited in PowerPoint | [`references/pptx-deck.md`](references/pptx-deck.md), [`references/layouts.md`](references/layouts.md), `NTL_STYLE/references/pptx.md` | `examples/build_or_buy_deck.py` (19 slides, every layout) or `examples/proposal_deck.py` (11 slides) |
| HTML deck | a talk or workshop that is presented (presenter notes, offline file, PDF) | [`references/html-deck.md`](references/html-deck.md), `NTL_STYLE/references/html.md` | `build_html.py init slides <dir>` |
| HTML version of a .pptx deck | the same deck in a web slide viewer (e.g. claude.ai) | [`references/html-from-pptx.md`](references/html-from-pptx.md) | `examples/build_or_buy_html.py` |

Always read `NTL_STYLE/references/brand.md`, `NTL_STYLE/references/writing.md` and the language file of the deck's language (`writing-en.md`, `writing-vi.md`, `writing-ja.md`) first, and `NTL_STYLE/references/diagrams.md` before drawing a diagram. When another skill calls this one (a proposal, a training topic), its own structure and decisions decide what goes on the slides; this skill decides how they are built and checked.

## Inputs

Ask for what is missing (question tool if the agent has one, otherwise chat) and echo the answers back before building:

- what the deck is for, the reader, the language (customer decks: English; training: Vietnamese with English technical terms);
- project or course name, document type for the kicker and footer (Proposal, Status report, Workshop…), version (ask whether earlier versions exist), month/year;
- format(s) from the table above;
- output folder; never guess it;
- source material; numbers come from the sources, never invented.

## Done means

1. The build ran with no warnings left unexplained (slide count vs `total`, `⚠` lines of the HTML builds).
2. You looked at every rendered slide (`render.sh` for .pptx, the PDF or `--png` preview for HTML), and for a deck in 2 formats at every .pptx / HTML pair.
3. Numbers and names agree everywhere they repeat (`writing.md` § Consistency).
4. The text passed `writing.md` § Self-review before delivery: `python3 NTL_STYLE/scripts/check_text.py` on the built .pptx / HTML shows no errors, every warning is fixed or explained, and you read the text once more for register and length.
5. Report the output files (full paths), the version, what was checked and what was not (e.g. charts not visible in Keynote, viewer not opened).
