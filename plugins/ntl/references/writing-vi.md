# Writing in Vietnamese

Adds to [`writing.md`](writing.md) for text in Vietnamese: training material (the default for training) and Vietnamese versions of business documents. Training adds its own term rules (first-use gloss, Glossary) in the training skill's `handbook.md`.

## Natural Vietnamese, English terms

- Sentences are natural Vietnamese; only the technical term stays in English (dataset, model, pipeline, deploy, prompt). Do not translate a term engineers use in English, and do not mix English grammar into the sentence ("các model's output", "đã được deploy-ed").
- One term per concept across the document and its companions (handbook ↔ slides ↔ quiz); follow the course's term table when there is one.
- No translation-ese. Write "NTL triển khai hệ thống", not "Hệ thống được triển khai bởi NTL"; "nhanh", not "một cách nhanh chóng"; "kiểm tra", not "tiến hành thực hiện việc kiểm tra". Avoid "nhằm mục đích", "đối với việc", "bởi vì vậy". `check_text.py` flags the common ones.
- Short sentences, one idea each; put the main point first, the condition after.

## Register: professional, written, concise

- Văn viết doanh nghiệp, kể cả tài liệu đào tạo. No khẩu ngữ: no "nhé", "nha", "ạ", "à", "thôi", "luôn", "cực kỳ", "siêu", "xịn", "ok", "kiểu như", "bla bla", no emoji, no exclamation marks.
- Concise: cut filler ("Có thể nói rằng", "Như chúng ta đã biết", "Trong bài viết này", "Một điều quan trọng cần lưu ý là", "về cơ bản", "thực sự"). State the point directly; one sentence, not two, when one is enough.
- Training: address the learner as "bạn" only where an instruction needs a subject; prefer impersonal instructions ("Chạy lệnh…", "Kiểm tra…"). Never "các em"; "chúng ta" only for something the reader and author really do together.
- Business documents for a Vietnamese customer or manager: formal ("Quý khách", "NTL Software đề xuất…"); no first names, no internal team or tool names (same rules as `writing.md`).

## Spelling and typography

- Text in Unicode NFC (pre-composed letters). Text pasted from macOS or a PDF may be decomposed (NFD) and break search and fonts; `check_text.py` flags it.
- Always with diacritics; never Vietnamese without dấu.
- One tone-mark placement for the whole document and its companions, the modern one by default: "hòa", "khóa", "thủy", "tùy" (not "hoà", "khoá", "thuỷ", "tuỳ"). Keep the customer's or course's existing choice when it is consistent.
- No space before `, . : ; ! ?`, one space after. Quotation marks “…” in body text; straight quotes only in code.
- Capitalise only the first word of a heading and proper names ("Thiết kế kiến trúc hệ thống", not "Thiết Kế Kiến Trúc Hệ Thống").

## Numbers, dates, units

- Digits for counts ("6 sự thật", "3 vai trò"); words only in idioms ("bên thứ ba", "cả hai", "thứ hai" as a weekday) and the article "một".
- Thousands separator `.` and decimal `,` ("2.500.000 ₫", "1,5 GB") in Vietnamese text; in English or Japanese versions use that language's format. Currency: symbol "₫" after the amount, or "VND" only in a column header naming the unit, never both styles in one document.
- Dates "16/12/2026" or "tháng 12/2026"; one style per document.
