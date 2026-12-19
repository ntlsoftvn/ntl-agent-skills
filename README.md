# NTL Agent Skills

Marketplace của NTL Software cho Claude và ChatGPT/Codex. Plugin **ntl** gom skill của các phòng ban trong NTL, dùng chung một bộ style NTL. Skill của phòng ban mới được thêm vào cùng plugin này.

Skill hiện có:

| Skill | Phòng ban | Làm gì |
|---|---|---|
| `ntl-proposal` | Kinh doanh / Delivery | Deck proposal (.pptx) cho PO / khách hàng: tóm tắt, kiến trúc hiện tại, vấn đề, giải pháp, lộ trình + team + effort, chi phí hạ tầng, giả định và rủi ro |
| `ntl-slides` | Mọi phòng ban | Slide theo style NTL: deck .pptx dựng bằng script, deck HTML cho buổi nói / workshop (HTML + PDF 16:9), bản HTML của deck .pptx cho trình xem slide. `ntl-proposal` và `ntl-training` dùng skill này để dựng slide |
| `ntl-style` | Mọi phòng ban | Bộ style NTL dùng chung cho các skill trên: màu, font, logo, cách viết, mẫu pptx / HTML, sơ đồ, script dựng file |
| `ntl-training` | Đào tạo | Tài liệu đào tạo: thiết kế khóa học / topic, handbook (HTML → PDF A4), slide HTML cho workshop (qua `ntl-slides`), quiz, kịch bản workshop |

Các skill dùng chung một bộ style NTL (màu, font, logo, cách đặt tên file, cách viết cho tiếng Việt, Anh, Nhật) ở skill `ntl-style` (`plugins/ntl/skills/ntl-style/`).

Repo này là nguồn duy nhất của plugin NTL chính thức. NTL Agent Plugin Hub (`ntl-agent-plugin-hub`) gắn repo này làm submodule `content/ntl-agent-skills` và nhập các skill `ntl-*` khi khởi động, nên thư mục skill ở đây giữ đúng layout của hub: mỗi skill một thư mục `ntl-<tên>/` nằm cạnh nhau.

## Cài đặt

Hướng dẫn cài từng bước có ảnh chụp màn hình: [docs/index.html](docs/index.html). Bật GitHub Pages từ thư mục `docs/` của nhánh `main` để có link gửi cho mọi người: `https://ntlsoftvn.github.io/ntl-agent-skills/`.

### Claude Desktop

1. Mở **Customize → Browse plugins** (hoặc **Settings → Plugins**) → **Add marketplace**.
2. Dán link repo, xác nhận. Marketplace có tên `ntl`.
3. Chọn **ntl** → **Install**.
4. Mở phiên mới. Gõ yêu cầu như "soạn proposal cho dự án X" hoặc gọi thẳng `/ntl:ntl-proposal`, `/ntl:ntl-slides`, `/ntl:ntl-training`.

### ChatGPT / Codex Desktop

1. Mở **Plugins** → **Add marketplace** (Codex: **Plugins → Marketplaces → Add**), dán link repo.
2. Cài **ntl**. Skill dùng được trong Codex và trong ChatGPT Work trên app desktop.
3. Mở phiên mới; trong Codex gõ `/skills` để thấy `ntl-proposal`, `ntl-slides`, `ntl-training`.

Tên menu có thể khác một chút theo phiên bản app.

### Không thêm được marketplace?

Người bảo trì chạy `python3 tools/pack.py` và gửi file trong `dist/`:

- **Claude Cowork:** mở `ntl.plugin` trong Cowork và bấm chấp nhận.
- **ChatGPT Work:** **Plugins → Skills → Create → Upload**, chọn `ntl-proposal.zip`, `ntl-slides.zip` hoặc `ntl-training.zip` (mỗi file là một skill đầy đủ, đã kèm `ntl-style` và `ntl-slides` khi skill đó cần, giống bản "full" tải từ hub).

### Cập nhật / gỡ

- Cập nhật: trong app, mở marketplace `ntl` → **Update**, rồi mở phiên mới (Claude Desktop có thể cần khởi động lại).
- Claude: nếu **Update** báo "On latest version" dù đã có bản mới, nghĩa là bản sao marketplace trên máy chưa được làm mới. Chạy lệnh sau trong terminal rồi mở phiên mới:

  ```bash
  claude plugin update ntl@ntl
  ```

  Lệnh này lấy marketplace mới nhất trước, rồi mới cập nhật plugin.
- Từ bản 0.3.0 plugin và marketplace đổi mã định danh thành `ntl` (trước là `ntl-plugin` / `ntl-marketplace`): ai đã cài bản cũ cần gỡ plugin và marketplace cũ, thêm lại từ link repo rồi cài `ntl`.
- Gỡ: **Uninstall** `ntl`, rồi xoá marketplace nếu không dùng nữa.

#### Bật tự cập nhật (Claude)

Với marketplace bên ngoài như `ntl`, Claude mặc định **không** tự cập nhật, nên app không tự báo có bản mới. Bật một lần cho mỗi máy, chọn một trong hai cách:

- Trong một phiên Claude Code, gõ `/plugin` → **Marketplaces** → chọn `ntl` → bật auto-update.
- Hoặc thêm `autoUpdate` vào mục `ntl` trong `~/.claude/settings.json` (giữ các mục khác như cũ):

  ```json
  {
    "extraKnownMarketplaces": {
      "ntl": {
        "source": { "source": "git", "url": "https://github.com/ntlsoftvn/ntl-agent-skills.git" },
        "autoUpdate": true
      }
    }
  }
  ```

Sau khi bật, mỗi lần mở phiên Claude sẽ kiểm tra marketplace `ntl` ở chế độ nền và cài bản mới nếu có. Bản mới có hiệu lực từ phiên tiếp theo. Với tài khoản Claude Team / Enterprise, admin có thể đặt mục trên trong managed settings để bật cho mọi người.

## Đóng góp

Plugin chính thức (`ntl-style`, `ntl-slides`, `ntl-proposal`, `ntl-training`) chỉ thay đổi trong repo này. NTL Agent Plugin Hub không nhận phiên bản mới của các plugin này qua trang **Đóng góp** hoặc qua agent.

### Đề xuất thay đổi

Mở **Issues → New issue → Đề xuất thay đổi skill** (hoặc nhấn **Tạo issue trên GitHub** trên trang plugin của hub), sau đó nhập skill cần đổi, nội dung cần thay đổi, lý do và một ví dụ. Không dùng tên khách hàng, dữ liệu thật hoặc tài liệu NDA. Người bảo trì xem issue, cập nhật skill và đóng issue khi phiên bản mới có trên hub.

Có thể yêu cầu agent: *“Tạo issue trong repo ntl-agent-skills đề xuất thay đổi cho skill ntl-proposal: thêm layout so sánh 3 phương án.”*

### Cập nhật skill (người bảo trì)

1. Tạo nhánh mới, sau đó sửa thư mục `plugins/ntl/skills/<tên>/`. Skill mới là một thư mục `ntl-<tên>/` mới, viết theo `ntl-style/references/skill-anatomy.md`.
2. Tăng `version` trong `ntl.json` của mỗi skill có file thay đổi: patch khi sửa lỗi, minor khi thêm quy tắc hoặc route. Không đổi version của skill khác.
3. Chạy `python3 tools/pack.py` và `claude plugin validate .`, sau đó mở pull request vào `main` và ghi số issue (`Closes #12`).
4. Sau khi merge, phát hành bản plugin mới theo [AGENTS.md](AGENTS.md) và cập nhật submodule trên hub. Hub phát hành phiên bản mới của các skill đã đổi, có tick xanh, khi khởi động.

## Máy cần có

| Công cụ | Dùng cho | Ghi chú |
|---|---|---|
| Python 3.9+ | `ntl-slides`, `ntl-proposal`, `ntl-training` | Có sẵn trên macOS. Lần đầu dựng .pptx skill tự cài gói `python-pptx` vào `~/.cache/ntl-agent-skills/python` (có hỏi trước) |
| Google Chrome | `training`, `slides` (render PDF, ảnh xem trước slide HTML) | |
| *Tuỳ chọn:* poppler (`brew install poppler`) | số trang Mục lục, ảnh xem trước | Không có thì dùng `pip install pypdf` cho Mục lục |
| *Tuỳ chọn:* Keynote hoặc LibreOffice | xem trước slide .pptx | Không có thì bỏ qua bước xem trước |

## Cho người bảo trì

```
.claude-plugin/marketplace.json      danh sách plugin cho Claude
.agents/plugins/marketplace.json     danh sách plugin cho Codex / ChatGPT
plugins/ntl/
  .claude-plugin/plugin.json         định nghĩa cho Claude
  .codex-plugin/plugin.json          định nghĩa cho Codex / ChatGPT
  assets/icon.png                    icon của plugin
  skills/ntl-style/                  style chung: references/ (brand, writing, pptx, html, diagrams, xlsx, skill-anatomy), assets/ (logo, font DejaVu + LICENSE, style.css), scripts/ (ntl_deck.py, ntl_html_slides.py, build_html.py, check_text.py, render, compare, preview)
  skills/ntl-<skill>/                mỗi skill: SKILL.md, ntl.json (tags, requires cho hub); tham chiếu style chung bằng NTL_STYLE = SKILL_DIR/../ntl-style
tools/pack.py                        kiểm tra skill, tạo file .plugin và zip skill cho app không thêm được marketplace
docs/index.html                      hướng dẫn cài đặt có ảnh chụp (GitHub Pages); logo và ảnh ở docs/assets/ (ảnh đã làm mờ lịch sử chat)
```

Thử bản local trước khi push:

```bash
claude plugin validate .
claude plugin marketplace add ./
claude plugin install ntl@ntl
codex plugin marketplace add .
codex plugin add ntl@ntl
```

Thử xong thì gỡ (`claude plugin uninstall …`, `claude plugin marketplace remove ntl`, `codex plugin remove …`, `codex plugin marketplace remove ntl`) rồi cài lại từ link GitHub. Quy tắc sửa repo ở [AGENTS.md](AGENTS.md).

Font DejaVu theo giấy phép trong `plugins/ntl/skills/ntl-style/assets/fonts/LICENSE`. Template đào tạo lấy từ repo `ntl-training-hub`.
