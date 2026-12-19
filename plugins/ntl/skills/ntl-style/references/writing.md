# Writing (shared by every NTL skill)

Rules settled over several review rounds with NTL readers. They apply to decks, documents and training material alike; a skill may add its own.

**Always:** professional business register in written language, never spoken or colloquial; concise, no filler, no repetition. This holds for every language and every document type, training included.

## Language

Read the file for each language the document uses, besides this one: [`writing-en.md`](writing-en.md) (English), [`writing-vi.md`](writing-vi.md) (Vietnamese), [`writing-ja.md`](writing-ja.md) (Japanese). Defaults: customer documents in English, Japanese versions for Japanese customers when asked, training in Vietnamese with English technical terms. A document in several languages is written from one source (string files or a CONTENT block per language) so every version says the same thing.

## Write for the actual reader

- Name the reader before writing (PO, customer executive, engineer, learner) and use their words. No internal jargon: a deck for the project's PO does not say "bid"; a learner handbook does not mention internal review rounds.
- Titles say what the slide or section is about, in summary form: "Summary", "Challenges 1/2: AWS services with no equivalent" — not teaser labels like "The challenge".
- Leave out what the reader will not act on (e.g. no "Decisions needed" slide unless asked). Ask before adding sections the user did not request.

## Short

- Few words; fragments over full sentences on slides; one message per slide or section.
- Prefer a table, a list of 3–6 items or a diagram over a paragraph.

## Professional register

- Write as a vendor addressing a customer, not as a colleague. Fragments are fine; slang, spoken shortcuts and filler are not (examples per language in the language files). Spell out abbreviations and internal terms on first use.
- No people's names (honorifics included), internal team or tool names, review labels ("Fixed:"), bare requirement codes without their label, or notes on how NTL works internally (AI tools, review rounds) in customer documents.

## Neutral, exact names

- Don't name a vendor, product or partner that is not contracted or confirmed. Say what it is ("VN Cloud", "an in-country cloud provider"), not "expected FPT".
- Call things by what they are, not by who pays: "dedicated GPU servers, bought separately", not "customer GPUs".
- Drop labels left over from internal iterations: "Lean architecture", not "Lean+"; "Extras", not "optional extras".
- Product names, features and prices change fast: verify them at writing time and say when they were checked.

## Numbers

- Digits, not number words, in every language and in titles, alt text and labels: "6 requirements", "8 options" (exceptions per language in the language files). Estimates carry "≈" or "~" ("≈ ¥178,000/month", "~4 months").
- One currency per document, the one the reader uses (yen for a Japanese reader; drop secondary currencies once the user picks one). State VAT and the exchange-rate date.
- Every money figure carries its currency symbol, wherever it appears (table cells, stats, chart data labels via a number format such as `'\\$0'` (Keynote shows it as "US$"; PowerPoint as "$"), body text): "$85", "¥120,000", "₫2,500,000", "€40". A currency in a column header or legend ("USD / month", "万円") does not replace the symbol on each number; the header then names the period only ("Per month"). Search for bare numbers in cost rows before delivering.
- Costs without a provider quote are labelled **"Reference cost"** and say where the prices come from.
- Effort: AI-assisted engineering is the default and is not called out; don't show a "traditional" figure next to it.
- Totals are stated once with their composition ("300 MD = 15 MM (280 MD core + 20 MD extras)"); rounding is part of the buffer, not a separate line.

## Consistency

- The document and its source data (estimate workbook, design doc) must agree. After every change, re-check every number that appears more than once (summary stats, roadmap totals, cost slide) and the cross-references (agenda page numbers, `N / total`, "Hình N").
- Check that numbers agree in meaning, not only in value: a total is not below one of its parts, and the explanation next to a figure matches it.
- Tables have no empty header cells; merge or fill them.
- When a wording or naming decision changes in one deliverable, apply it to the companion deliverables too (deck ↔ workbook).
- Report what was changed, what was checked and what was not.

## Self-review before delivery

Every skill runs this on the built files (not only the source), for every language version:

1. Run the text check and fix every `error`; read every `warn` and fix it or say why it stays:
   `python3 NTL_STYLE/scripts/check_text.py <files…>` (.pptx, .xlsx, .html, .md, .json string files; add `--ban <word>` for names that must not appear, e.g. the customer's internal codes, people's names, "bid"). It finds number words, mixed currencies and bare amounts, placeholders and review labels, colloquial and filler words, Vietnamese NFD text, missing diacritics and mixed tone marks, Japanese full-width letters, half-width katakana and mixed です・ます / だ・である.
2. Read the text once more as the reader, against this file and the language file:
   - register: written business language, no colloquial words, no filler, no hype;
   - concise: every sentence says something new; nothing the reader will not act on;
   - terms: one term per concept, same as the companion files; abbreviations spelled out on first use;
   - names: no people, internal teams or tools, uncontracted vendors, client data in examples;
   - numbers: agree everywhere they repeat (§ Consistency), with symbols and ≈ where needed.
3. In the report, say which files and languages were checked, what the script found and what was fixed, and what a person still has to review (e.g. a native check of Japanese text).
