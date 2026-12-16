# Writing in English

Adds to [`writing.md`](writing.md) for text in English: customer decks, workbooks and documents (the default for customer documents), and the English terms kept in Vietnamese or Japanese text.

## Register

- A vendor writing to a customer: "transferred manually", "traceability", "lineage", not "moved by hand", "picked by hand", "the trail breaks". Fragments are fine on slides; slang, spoken shortcuts and contractions ("don't", "it's", "we'll") are not in customer documents.
- "Current state" or "currently", not "today". Spell out abbreviations and internal terms on first use: "bounding box (bbox)", "ground truth", not "GT". Well-known ones (AWS, GPU, API) need no expansion.
- Concise: cut throat-clearing and filler ("It is worth noting that", "In order to" → "To", "basically", "actually", "very", "really", "As mentioned above"). One sentence when one is enough.
- No sales filler or hype: "seamless", "cutting-edge", "world-class", "state-of-the-art", "robust", "game-changer", "leverage", "delve", "in today's fast-paced …". Say what the thing does and what it costs.
- Active voice with a clear subject ("NTL migrates the data"), not "the data will be migrated".

## Titles and lists

- Titles in sentence case ("Challenges 1/2: AWS services with no equivalent"); Title Case only for names, the cover title and file names.
- List items are parallel (all fragments or all sentences, the same grammatical start); fragments have no closing period.

## Numbers, dates, units

- Digits for every count, also under 10 ("6 requirements", "3 phases"); when "one" means "only", write "a single …". `check_text.py` flags `one` … `nine`.
- Thousands separator comma ("¥1,200,000"); space between number and unit ("16 GB", "4 weeks"), none before "%".
- Dates are unambiguous: "December 2026" on covers, "16 Dec 2026" or "2026-12-16" in tables; never "03/04/2026". One date format per document.
- One spelling variant per document: US English unless the customer writes British English.
