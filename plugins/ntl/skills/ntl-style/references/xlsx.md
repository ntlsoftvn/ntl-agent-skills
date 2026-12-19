# Excel workbooks (.xlsx, shared)

Customer workbooks (estimates, analyses) are written with a build script (openpyxl), kept next to the document and re-run after every change; never hand-edit the generated file. If `import openpyxl` fails, tell the user it downloads the pip package openpyxl before installing it. Colours from `brand.md`; file names and versions as in `brand.md`.

## Sheets every customer workbook has

- **Cover** (first sheet): a frame with navy bars at top and bottom, the NTL logo, "<Customer> 御中" in Japanese ("Prepared for <Customer>" in English, "Kính gửi: <Customer>" in Vietnamese), the title on 2 lines (project name, then document type), and a small Version / Date table. When the user gives a cover to follow, keep its layout exactly and change only the colours to the brand.
- **Contents** (second sheet): one row per sheet with a link to it, what it holds and what it is for ("For the decision" in orange, "Reference").
- **Revision history** (last sheet): Date · Updated by · A/M/D (added, modified, deleted, with that legend) · Change · Version. The cover reads its version and date from the last row by formula, so a new row updates it. Releasing 1.0 clears the history to one row: "<date> · NTL Software · A · Document created · 1.0".
- The title is a document name ("<Project> – Data Management: Analysis of Existing Products"), never a question.

## Layout

- Body text 12 pt; secondary text (reasons in a matrix, a type line) 11 pt, never below 10; section titles 14 pt, sheet title 18 pt. Font: Verdana as in `brand.md` unless the user picked another; Japanese versions Meiryo.
- One item per cell. Document facts are label/value rows (Prepared by | NTL Software), never one cell joined with "·". A sheet's subtitle is one sentence; dates, sources and caveats go in a Notes block at the end of the sheet, one per row.
- A legend is vertical: the label "Legend" in column A, then one row per entry, the mark in one column and its text in the next, the "–" row included.
- Size column spans to their content (a 1–2 word Type column does not span 4 columns), and give every table the same column grid when two tables share a sheet.
- Sheet names say what the sheet holds ("Summary", "Product comparison", "Detail – Ratings"); reference sheets share a prefix ("Detail –"); at most 31 characters. Cross-references use the sheet name ("see Detail – Ratings").
- Diagrams: SVG rendered to PNG at 2.5–3× its displayed size (`preview_svg.py --scale 3`), placed scaled down, so text stays sharp when zoomed.

## Result marks

- Marks are the characters 〇 △ ✕ (and a grey "–"), one per cell in their own narrow column, coloured as in `brand.md` (positive, neutral, negative), **not bold** (bold thickens ✕ but not the outlined 〇 △), in a font that has all 3 (Yu Gothic, fallback MS Gothic). Not images: reviewers edit cells, and `COUNTIF` counts the marks.
- The reason goes in the next cell, in the body font.
- Count and score rows are formulas over the mark cells (`=COUNTIF(C5:C15,"〇")`, `=2*COUNTIF(…,"〇")+COUNTIF(…,"△")`).

## Before saving

- Reset every sheet view (no leftover freeze panes or selections tied to a removed pane, active cell A1): leftovers make Excel offer to repair the file even though Numbers opens it.
- No overlapping merged ranges; formulas only reference sheets that exist under their translated names.

## Language versions

- One script writes every language from string files (`i18n/vi.json`, `i18n/ja.json`) and lists the strings still missing a translation.
- Wording per language: [`writing-vi.md`](writing-vi.md), [`writing-ja.md`](writing-ja.md), [`writing-en.md`](writing-en.md). In short: Vietnamese in business register with English technical terms; Japanese です・ます in sentences and notes, noun style in table cells; one term per concept across the file; the customer's own term when they name one.
- Translated sheet names change formula references: check the cover's formula in each version (Numbers fails on sheet names with Vietnamese diacritics; Excel does not).

## Check

Run `python3 NTL_STYLE/scripts/check_text.py` on every language version (and on the `i18n/*.json` string files). Open every version (Numbers or LibreOffice if Excel is not available), look at every sheet for cut text and layout, and check counts against the script. Say when a file was not opened in Excel.
