---
name: ntl-style
description: Bộ style NTL dùng chung cho các skill NTL (màu, font, logo, cách viết, mẫu pptx/HTML, sơ đồ, script dựng file). Các skill khác đọc file ở đây; chỉ dùng trực tiếp khi người dùng hỏi về quy chuẩn NTL, "NTL style", "brand NTL", "quy cách tài liệu NTL".
---

# NTL style

Gói dùng chung, được cài cạnh các skill cần nó (`requires: ["ntl-style"]` trong `ntl.json` của skill đó).
Skill khác trỏ tới đây bằng `NTL_STYLE` = `SKILL_DIR/../ntl-style`.

| Thư mục | Có gì |
|---|---|
| `references/` | brand.md (màu, font, logo), writing.md (cách viết) và writing-vi.md, writing-en.md, writing-ja.md (theo ngôn ngữ), pptx.md, html.md, diagrams.md, xlsx.md, skill-anatomy.md (cách viết một skill NTL), component-review.md (ai duyệt gì) |
| `assets/` | logo, font DejaVu (+ LICENSE), style.css (A4), html_slides.css (slide HTML) |
| `scripts/` | ntl_deck.py (pptx), ntl_html_slides.py (bản HTML của deck), build_html.py (template, HTML → PDF), render.sh, setup_python.sh, compare.py, preview_svg.py, svg_arrows.py, check_text.py (kiểm tra câu chữ) |

Khi người dùng hỏi về quy chuẩn NTL, đọc file tương ứng trong `references/` rồi trả lời theo đó.
