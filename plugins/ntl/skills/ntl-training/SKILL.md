---
name: ntl-training
description: Design, write, build and release NTL Software training material in NTL style - course and topic design (course.md, topic.md, objectives, assessment), topic handbooks (HTML source to A4 PDF), HTML slide decks for workshops and topics (built with the slides skill), self-contained quiz pages, and workshop scripts. Use for requests such as "thiết kế khóa học", "mở khóa học mới", "tạo topic mới", "soạn handbook", "viết tài liệu đào tạo", "sửa chương 3", "thêm hình", "vẽ lại Hình 5", "build PDF", "check ngắt trang", "so với bản cũ", "lên v1.1", "thêm thuật ngữ vào Glossary", "tạo quiz", "thêm câu hỏi", "soạn slide workshop", "design a training course", "write a handbook", "make workshop slides", "build a quiz".
---

# NTL training material

Training material of NTL Software, made the way the ntl-training-hub repo makes it, but in any folder the user chooses. A topic's **handbook HTML is the single source of truth**; PDFs and built slides are derived files and are never edited by hand.

## Paths

- `SKILL_DIR`: the folder containing this `SKILL.md`. Templates are in `SKILL_DIR/templates/`, rules in `SKILL_DIR/references/`.
- `NTL_STYLE`: `SKILL_DIR/../ntl-style` (the ntl-style plugin, installed next to this skill). Shared NTL style is in `NTL_STYLE/references/`, `NTL_STYLE/assets/`, and tools in `NTL_STYLE/scripts/`.
- `SLIDES`: `SKILL_DIR/../ntl-slides` (the ntl-slides plugin, installed next to this skill). Slides are made with it: its `references/html-deck.md` and the `slides` template.

## Before anything

1. Ask for what is missing (with a question tool if the agent has one, otherwise in chat), then echo the answers back:
   - what to make: course design, topic design, handbook, slides, quiz, workshop, or a new version of one of them;
   - the **working folder** (where sources live) and the **output folder** (where PDFs go); never guess them from the current directory;
   - course code and topic code (UPPERCASE), course and topic names, version, audience, language (default: Vietnamese with English technical terms);
   - source material (notes, documents, existing handbook).
2. Read `NTL_STYLE/references/brand.md`, `NTL_STYLE/references/writing.md`, `NTL_STYLE/references/writing-vi.md` (and `writing-en.md` or `writing-ja.md` for material in those languages), `NTL_STYLE/references/html.md`, and `NTL_STYLE/references/diagrams.md` before drawing figures.
3. Check tools once: `python3` (`python` on Windows, or wherever `python3` is not found; commands below say `python3`), Google Chrome (or Chromium; `CHROME=/path` if elsewhere). Optional: poppler (`pdftotext`, `pdftoppm`) or `pip install pypdf` for table-of-contents numbers; `pip install fonttools` for glyph checks; `pip install pillow` for `compare.py`. Say what is missing and what it costs (e.g. "no page numbers in the TOC") instead of failing silently.

## Routes

| Request | Read | Start from |
|---|---|---|
| Design a course | `references/course-design.md` | `build_html.py init course <dir>` |
| Design a topic | `references/course-design.md` | `build_html.py init topic <dir>` |
| Write or edit a handbook | `references/handbook.md` | `build_html.py init handbook <dir>` |
| Slides for a talk or topic | the slides skill: `SLIDES/references/html-deck.md` | `build_html.py init slides <dir>` |
| Quiz | `references/quiz.md` | `build_html.py init quiz <dir>` |
| Workshop | `references/workshop.md` (+ the slides skill's `html-deck.md`) | `build_html.py init workshop <dir>` |
| New version / release | `references/handbook.md` § Release | the existing source |

`build_html.py` is `python3 NTL_STYLE/scripts/build_html.py`; run it with `--help` for every command. `init` never overwrites an existing file unless given `--force`.

## Working rules

- Objectives first (backward design): objectives → assessment → content. Each question or rubric criterion maps to one objective.
- Keep each figure in its own `assets/fig-NN.svg`; "Hình N" numbering matches the file names.
- Use only the classes of the shared stylesheet; do not edit `ntl-assets/style.css` in a document folder.
- Verify product names, figures and prices before writing them; note the date checked.
- Never put client data or names in examples; use fictional examples.

## Done means

1. The build ran with no `⚠` warnings left unexplained.
2. You looked at the rendered pages (`pdftoppm -r 60 -png …`, then read the images): no table or figure split across pages, no overflow, no near-empty page or slide.
3. Quiz: `#check` shows no errors; versions of handbook and quiz match.
4. The text passed `writing.md` § Self-review before delivery: `python3 NTL_STYLE/scripts/check_text.py` on the handbook, slides and quiz HTML and the `.md` design files shows no errors and every warning is fixed or explained; terms match the course's term table and are glossed on first use; every quiz question maps to an objective; examples hold no client data.
5. Report the output files (full paths), the version, what you checked, and anything not checked.
