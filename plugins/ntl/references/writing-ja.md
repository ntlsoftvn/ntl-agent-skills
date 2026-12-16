# Writing in Japanese

Adds to [`writing.md`](writing.md) for text in Japanese: Japanese versions of decks and workbooks for Japanese customers. When unsure of a business term, keep the customer's own wording; ask for a native review before sending a document written in Japanese from scratch, and say in the report whether one was done.

## Register

- Sentences and notes in です・ます; table cells, slide bullets and titles in 体言止め (noun style). Never mix だ・である with です・ます in sentences. `check_text.py` flags plain-form sentence endings next to です・ます.
- The customer is 貴社 (in writing; 御社 only in spoken scripts), NTL is 弊社. The workbook cover says 「<Customer> 御中」.
- 書き言葉のビジネス文書。No spoken forms (「〜じゃない」「〜けど」「すごく」「ちょっと」「〜って」), no 「！」, no emoji.
- Concise: one point per sentence; cut redundant openings and endings (「〜ということになります」→「〜です」, 「〜することができます」→「〜できます」, 「〜を行う」→ the verb itself where natural).
- Polite, not excessive: 「ご確認ください」「ご提案します」, not stacked keigo (「させていただきます」 repeated in every sentence).
- One term per concept across the file (要件, 機能, 工数 …); use the customer's own term when they name one. Katakana loanwords in their usual form (データ, サーバー, ユーザー with the long vowel mark).

## Typography

- Japanese punctuation 「、」「。」; never 「，」「．」. Brackets 「」 for quotes and names, （） full width around Japanese text.
- Letters and digits half width (`AWS`, `16 GB`, `3か月`); no full-width ASCII (Ａ, ３) and no half-width katakana (ｶﾀｶﾅ).
- No space between Japanese and an English word or number, unless the document already uses one consistently.
- Office: Japanese text needs a Japanese font (Meiryo or Yu Gothic for body text in Japanese versions; see `xlsx.md`); check the render for missing glyphs (□) and line breaks inside a word.

## Numbers, dates, money

- Arabic digits for counts and quantities ("3つの課題", "6件", "4週間"); kanji numerals only in fixed words (一般, 一部, 統一, 一覧).
- Money: one style per document, "¥1,200,000" or "120万円" (万 for round amounts in prose, full figures in tables), and say 税込 or 税抜.
- Dates "2026年12月16日" in text, "2026/12/16" in tables; months "2026年12月".
