# Writing (shared by every NTL skill)

Rules settled over several review rounds with NTL readers. They apply to decks, documents and training material alike; a skill may add its own.

## Write for the actual reader

- Name the reader before writing (PO, customer executive, engineer, learner) and use their words. No internal jargon: a deck for the project's PO does not say "bid"; a learner handbook does not mention internal review rounds.
- Titles say what the slide or section is about, in summary form: "Summary", "Challenges 1/2: AWS services with no equivalent" — not teaser labels like "The challenge".
- Leave out what the reader will not act on (e.g. no "Decisions needed" slide unless asked). Ask before adding sections the user did not request.

## Short

- Customer documents: English unless the user asks otherwise. Training material: Vietnamese with English technical terms (see the training skill).
- Few words; fragments over full sentences on slides; one message per slide or section.
- Prefer a table, a list of 3–6 items or a diagram over a paragraph.

## Professional register

- Write as a vendor addressing a customer, not as a colleague: "transferred manually", "traceability", "lineage", not "moved by hand", "picked by hand", "the trail breaks". Fragments are fine; slang and spoken shortcuts are not. Write "current state" or "currently", not "today"; spell out abbreviations and internal terms on first use ("bounding box (bbox)", "ground truth", not "GT").
- No people's names (honorifics included), internal team or tool names, review labels ("Fixed:"), bare requirement codes without their label, or notes on how NTL works internally (AI tools, review rounds) in customer documents.

## Neutral, exact names

- Don't name a vendor, product or partner that is not contracted or confirmed. Say what it is ("VN Cloud", "an in-country cloud provider"), not "expected FPT".
- Call things by what they are, not by who pays: "dedicated GPU servers, bought separately", not "customer GPUs".
- Drop labels left over from internal iterations: "Lean architecture", not "Lean+"; "Extras", not "optional extras".
- Product names, features and prices change fast: verify them at writing time and say when they were checked.

## Numbers

- Digits, not number words, in every language and in titles, alt text and labels: "6 requirements", "8 options". When "one" means "only", write "a single …". Search for `one` … `nine` before delivering. Estimates carry "≈" or "~" ("≈ ¥178,000/month", "~4 months").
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
