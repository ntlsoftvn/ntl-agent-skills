#!/usr/bin/env python3
"""Check the text of NTL deliverables against the writing rules (references/writing*.md).

Reads .pptx (slides and notes), .xlsx (text cells), .html/.htm (no code, script or style),
.md/.txt (outside code fences) and .json string files. Each paragraph or cell is checked
with the rules of its language (Vietnamese, Japanese or English, detected per paragraph),
then the whole file for consistency (currencies, tone marks, Japanese styles).

  python3 check_text.py deck.pptx workbook.xlsx index.html [--ban bid --ban "Project X"]

error = breaks a rule; warn = probably breaks one, read it and decide.
Exit code 1 when there is an error (or a warning with --strict). Standard library only.
"""
import argparse
import html.parser
import json
import re
import sys
import unicodedata
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

# ---------------------------------------------------------------- text extraction

NS_A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
NS_S = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
NS_R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"


def _xml(z, name):
    import xml.etree.ElementTree as ET
    return ET.fromstring(z.read(name))


def _num(name):
    m = re.search(r"(\d+)\.xml$", name)
    return int(m.group(1)) if m else 0


def units_pptx(path):
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        for kind, pat in (("slide", r"ppt/slides/slide\d+\.xml$"), ("notes", r"ppt/notesSlides/notesSlide\d+\.xml$")):
            for n in sorted((x for x in names if re.match(pat, x)), key=_num):
                for p in _xml(z, n).iter(NS_A + "p"):
                    text = "".join(t.text or "" for t in p.iter(NS_A + "t"))
                    if text.strip():
                        yield f"{kind} {_num(n)}", text


def units_xlsx(path):
    with zipfile.ZipFile(path) as z:
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            for si in _xml(z, "xl/sharedStrings.xml").iter(NS_S + "si"):
                shared.append("".join(t.text or "" for t in si.iter(NS_S + "t")))
        rels = {r.get("Id"): r.get("Target") for r in _xml(z, "xl/_rels/workbook.xml.rels")}
        for sh in _xml(z, "xl/workbook.xml").iter(NS_S + "sheet"):
            target = rels.get(sh.get(NS_R + "id"), "")
            target = target.lstrip("/")
            target = target if target.startswith("xl/") else "xl/" + target
            if target not in z.namelist():
                continue
            for c in _xml(z, target).iter(NS_S + "c"):
                t, text = c.get("t"), None
                if t == "s":
                    v = c.find(NS_S + "v")
                    text = shared[int(v.text)] if v is not None and v.text else None
                elif t == "inlineStr":
                    text = "".join(x.text or "" for x in c.iter(NS_S + "t"))
                elif t == "str":
                    v = c.find(NS_S + "v")
                    text = v.text if v is not None else None
                if text and text.strip():
                    yield f"{sh.get('name')}!{c.get('r')}", text


BLOCK = {"p", "li", "td", "th", "h1", "h2", "h3", "h4", "h5", "h6", "figcaption", "caption", "div",
         "section", "aside", "blockquote", "dt", "dd", "title", "label", "button", "option", "br", "tr", "header", "footer"}
SKIP = {"script", "style", "pre", "code", "kbd", "samp", "svg", "math", "template"}


class _HTML(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.buf, self.line, self.skip = [], [], None, 0

    def flush(self):
        text = " ".join("".join(self.buf).split())
        if text:
            self.out.append((f"line {self.line}", text))
        self.buf, self.line = [], None

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            if not self.skip and tag in ("code", "kbd", "samp"):
                self.buf.append("⟨code⟩")  # inline code keeps its place in the sentence
            self.skip += 1
        elif tag in BLOCK:
            self.flush()
        for k, v in attrs:  # alt text and titles are read too
            if k in ("alt", "title", "aria-label") and v and not self.skip:
                self.out.append((f"line {self.getpos()[0]} ({k})", v))

    def handle_endtag(self, tag):
        if tag in SKIP:
            self.skip = max(0, self.skip - 1)
        elif tag in BLOCK:
            self.flush()

    def handle_data(self, data):
        if self.skip:
            return
        if self.line is None and data.strip():
            self.line = self.getpos()[0]
        self.buf.append(data)


def units_html(path):
    p = _HTML()
    p.feed(Path(path).read_text(encoding="utf-8"))
    p.flush()
    return p.out


def units_text(path):
    fence = False
    for i, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        if line.lstrip().startswith("```"):
            fence = not fence
            continue
        if not fence and line.strip():
            yield f"line {i}", re.sub(r"`[^`]*`", "⟨code⟩", line)


def units_json(path):
    def walk(node, where):
        if isinstance(node, str):
            if node.strip():
                yield where or "$", node
        elif isinstance(node, dict):
            for k, v in node.items():
                yield from walk(v, f"{where}.{k}" if where else k)
        elif isinstance(node, list):
            for i, v in enumerate(node):
                yield from walk(v, f"{where}[{i}]")
    yield from walk(json.loads(Path(path).read_text(encoding="utf-8")), "")


READERS = {".pptx": units_pptx, ".xlsx": units_xlsx, ".html": units_html, ".htm": units_html,
           ".md": units_text, ".txt": units_text, ".json": units_json}

# ---------------------------------------------------------------- language

JA_CHARS = re.compile(r"[぀-ヿㇰ-ㇿｦ-ﾟ]")  # kana (kanji alone could be Chinese)
VI_CHARS = re.compile(r"[ăâđêôơưĂÂĐÊÔƠƯàáảãạằắẳẵặầấẩẫậèéẻẽẹềếểễệìíỉĩịòóỏõọồốổỗộờớởỡợùúủũụừứửữựỳýỷỹỵ]", re.I)


def language(text):
    t = unicodedata.normalize("NFC", text)
    if JA_CHARS.search(t):
        return "ja"
    if VI_CHARS.search(t):
        return "vi"
    return "en" if re.search(r"[A-Za-z]", t) else None

# ---------------------------------------------------------------- rules: (id, severity, regex, message)

W = r"(?<![\w-])"  # word start that also works for Vietnamese letters
E = r"(?![\w-])"

COMMON = [
    ("placeholder", "error", re.compile(r"\b(TODO|TBD|FIXME|XXX|lorem ipsum)\b|\{\{|\}\}|<[A-Za-zÀ-ỹ][^<>]{0,40}>|\b(MM/YYYY|YYYY)\b", re.I),
     "placeholder or template text left in"),
    ("review-label", "error", re.compile(r"^\s*(Fixed|Updated|Changed|New|Note to self|Đã sửa|Sửa|Cập nhật|修正済み|修正)\s*[:：]", re.I),
     "review label in the deliverable"),
    ("exclamation", "warn", re.compile(r"[!！]"), "exclamation mark: not business register"),
    ("emoji", "warn", re.compile("[\U0001F300-\U0001FAFF\u2705\u274C\u2728\u2B50\u26A1\u2757\u2753\u263A\u2764]"), "emoji: not business register"),
    ("currency-code", "warn", re.compile(r"\d[\d,.]*\s?(USD|JPY|VND|EUR|VNĐ)\b"), "amount with a currency code: use the symbol ($85, ¥120,000, 2.500.000 ₫)"),
    ("bare-amount", "warn", re.compile(r"(?<![$¥₫€\d.,])\b\d[\d,.]*\s*(/\s*(month|year|mo|yr|tháng|năm|月|年)|per (month|year)|mỗi tháng|mỗi năm)", re.I),
     "amount per period without a currency symbol"),
]

EN = [
    ("number-word", "error", re.compile(r"\b(two|three|four|five|six|seven|eight|nine)\b(?![-‐]?(?:fold|thirds?))", re.I), "number word: use digits"),
    ("number-word", "warn", re.compile(r"(?<!\bno )(?<!\bany)\bone\b(?! another| of a kind|[-‐])", re.I), "'one': use 1, or 'a single' when it means 'only'"),
    ("contraction", "warn", re.compile(r"\b\w+n't\b|\b(it's|that's|we're|you're|they're|we'll|you'll|we've|let's|there's)\b", re.I), "contraction: not in customer documents"),
    ("today", "warn", re.compile(r"\btoday\b", re.I), "'today': write 'currently' or 'current state'"),
    ("filler", "warn", re.compile(r"\b(basically|actually|really|very|simply|just|it is worth noting|it's worth noting|needless to say|as mentioned (above|earlier)|in order to)\b", re.I), "filler: cut it"),
    ("hype", "warn", re.compile(r"\b(seamless(ly)?|cutting[- ]edge|world[- ]class|state[- ]of[- ]the[- ]art|game[- ]changer|revolutionary|leverag(e|es|ing)|delve|robust|best[- ]in[- ]class|in today's)\b", re.I), "hype or filler word: say what it does"),
    ("colloquial", "warn", re.compile(r"\b(gonna|wanna|kinda|sorta|stuff|things like that|a lot of|lots of|ok|okay|super|awesome|cool)\b", re.I), "colloquial: use written business English"),
    ("repeated-word", "warn", re.compile(r"\b([A-Za-z]+)\s+\1\b", re.I), "repeated word"),
    ("space-before-punct", "warn", re.compile(r"\w\s+[,.;:?](?=\s|$)"), "space before punctuation"),
]

VI_NUM = r"(hai|ba|bốn|năm|sáu|bảy|tám|chín|mười)"
VI_NOUN = (r"(bước|vai trò|phần|loại|chương|mục|nhóm|lớp|tầng|cách|câu|ý|điểm|lựa chọn|yêu cầu|tiêu chí|giai đoạn|tuần|"
           r"ngày|giờ|người|thành phần|nguyên tắc|sự thật|lỗi|trường hợp|bài|module|topic|slide|trang|dòng|cột|hàng|"
           r"vấn đề|công cụ|dịch vụ|sản phẩm|phương án|kịch bản|mô hình|thao tác|quy tắc|nhiệm vụ|kỹ năng)")
VI = [
    ("number-word", "warn", re.compile(rf"(?<!\bcả )(?<!\bthứ ){W}{VI_NUM}\s+{VI_NOUN}{E}", re.I), "số viết bằng chữ: dùng chữ số (\"3 bước\")"),
    ("translationese", "warn", re.compile(rf"{W}(được\s+(?:\S+\s+){{1,4}}bởi|một cách|tiến hành|thực hiện việc|nhằm mục đích|đối với việc|bởi vì vậy|vào trong){E}", re.I),
     "văn dịch / rườm rà: viết câu chủ động, ngắn"),
    ("colloquial", "error", re.compile(rf"{W}(nhé|nha|nhỉ|ạ|xịn|xịn xò|oke|kiểu như|bla bla|vân vân và mây mây|ngon lành|chuẩn chỉnh|bá đạo|khủng){E}", re.I),
     "khẩu ngữ: dùng văn viết doanh nghiệp"),
    ("colloquial", "warn", re.compile(rf"{W}(thôi|cực kỳ|cực kì|siêu (?:nhanh|tốt|rẻ|đẹp|mạnh|dễ)|ok|okay|luôn và ngay|cứ thế){E}", re.I),
     "có thể là khẩu ngữ: kiểm tra lại"),
    ("filler", "warn", re.compile(rf"{W}(có thể nói rằng|như chúng ta đã biết|trong bài viết này|một điều quan trọng cần lưu ý là|cần lưu ý rằng|về cơ bản|thực sự|thật sự|nói chung là|nói một cách khác){E}", re.I),
     "từ đệm, rườm rà: bỏ"),
    ("cac-em", "error", re.compile(rf"{W}các em{E}", re.I), "\"các em\": dùng cách viết trung tính hoặc \"bạn\""),
    ("space-before-punct", "warn", re.compile(r"\w\s+[,.;:?](?=\s|$)"), "dấu câu: không có khoảng trắng trước"),
]

JA = [
    ("fullwidth-ascii", "error", re.compile(r"[Ａ-Ｚａ-ｚ０-９]+"), "全角英数字: 半角にする"),
    ("halfwidth-kana", "error", re.compile(r"[ｦ-ﾟ]+"), "半角カタカナ: 全角にする"),
    ("ja-punct", "error", re.compile(r"[，．]"), "「，」「．」: 「、」「。」にする"),
    ("number-word", "warn", re.compile(r"(?<![第統一])[二三四五六七八九十]+(?=つ|個|件|名|人|点|回|章|週間|か月|ヶ月|カ月|日間|時間|段階|種類|項目|ステップ|台|社|案)"),
     "漢数字: 算用数字にする（3つ、6件）"),
    ("colloquial", "error", re.compile(r"じゃない|けど|すごく|すごい|ちょっと|っていう|って(?=[、。]|$)|めっちゃ|やっぱり|みたいな"), "話し言葉: 書き言葉にする"),
    ("filler", "warn", re.compile(r"ということになります|することができます|させていただきます.*させていただきます"), "冗長な表現: 短くする"),
    ("fullwidth-space", "warn", re.compile(r"　"), "全角スペース"),
]

PLAIN_END = re.compile(r"(だ|である|だった|であった|ない|た|る|う|い)。")
POLITE_END = re.compile(r"(です|ます|ました|ません|でした|ください|ましょう)。")
CURRENCIES = {"$": re.compile(r"(?<![A-Z])\$\s?\d"), "¥": re.compile(r"¥\s?\d"), "円": re.compile(r"\d\s?(万|千|億)?円"),
              "₫": re.compile(r"\d\s?₫|₫\s?\d"), "€": re.compile(r"€\s?\d"),
              "USD": re.compile(r"\bUSD\b"), "JPY": re.compile(r"\bJPY\b"), "VND": re.compile(r"\bVNĐ?\b")}
TONE_OLD = re.compile(r"(?<![qgQG])([oO][àáảãạ]|[oO][èéẻẽẹ]|[uU][ỳýỷỹỵ])(?![a-zà-ỹ])")
TONE_NEW = re.compile(r"(?<![qgQG])([òóỏõọ][aeAE]|[ùúủũụ][yY])(?![a-zà-ỹ])")
NO_DIACRITICS = {"khong", "duoc", "nguoi", "cua", "nhung", "mot", "cac", "voi", "tai lieu", "hoc vien", "trong", "dung", "nhu", "phai", "chung ta", "bai"}

# ---------------------------------------------------------------- check


def check(path, bans):
    found = []
    reader = READERS.get(Path(path).suffix.lower())
    if reader is None:
        return [(path, "-", "error", "unsupported", f"cannot read {Path(path).suffix} files", "")]
    currencies, tone, ja_style = defaultdict(list), defaultdict(list), defaultdict(list)

    def add(where, sev, rule, msg, text, m=None):
        if m is not None:
            a, b = max(0, m.start() - 25), min(len(text), m.end() + 25)
            snip = ("…" if a else "") + text[a:b] + ("…" if b < len(text) else "")
        else:
            snip = text[:70] + ("…" if len(text) > 70 else "")
        found.append((path, where, sev, rule, msg, snip))

    for where, raw in reader(path):
        if not unicodedata.is_normalized("NFC", raw):
            add(where, "error", "nfd", "text not in Unicode NFC (decomposed letters): normalise it", raw)
        text = unicodedata.normalize("NFC", raw)
        lang = language(text)
        rules = COMMON + {"en": EN, "vi": VI, "ja": JA}.get(lang, [])
        for rule, sev, rx, msg in rules:
            for m in rx.finditer(text):
                add(where, sev, rule, msg, text, m)
        for word in bans:
            for m in re.finditer(rf"(?<!\w){re.escape(word)}(?!\w)", text, re.I):
                add(where, "error", "banned", f"'{word}' must not appear", text, m)
        if lang == "en":
            hits = {w for w in NO_DIACRITICS if re.search(rf"\b{w}\b", text.lower())}
            if len(hits) >= 3:
                add(where, "error", "no-diacritics", "Vietnamese without diacritics", text)
        for cur, rx in CURRENCIES.items():
            if rx.search(text):
                currencies[cur].append(where)
        if lang == "vi":
            for key, rx in (("old", TONE_OLD), ("new", TONE_NEW)):
                for m in rx.finditer(text):
                    a = text.rfind(" ", 0, m.start()) + 1
                    tone[key].append((where, text[a:m.end()]))
        if lang == "ja":
            for m in PLAIN_END.finditer(text):
                if not POLITE_END.search(text[max(0, m.start() - 4):m.end()]):
                    ja_style["plain"].append((where, text[max(0, m.start() - 15):m.end()]))
            for m in POLITE_END.finditer(text):
                ja_style["polite"].append((where, m.group(0)))

    groups = [{"$", "USD"}, {"¥", "円", "JPY"}, {"₫", "VND"}, {"€"}]
    used = [g for g in groups if g & set(currencies)]
    if len(used) > 1:
        detail = "; ".join(f"{c} ({currencies[c][0]}…)" for g in used for c in sorted(g & set(currencies)))
        add("-", "warn", "mixed-currency", "more than 1 currency in the document: keep the reader's", detail)
    for g in used:
        styles = sorted(g & set(currencies))
        if len(styles) > 1:
            add("-", "warn", "currency-style", f"several styles for one currency: {', '.join(styles)}; pick one",
                "; ".join(f"{s} at {currencies[s][0]}" for s in styles))
    if tone["old"] and tone["new"]:
        ex = lambda k: ", ".join(sorted({w for _, w in tone[k]})[:5])
        add("-", "warn", "tone-mark-mix", f"2 tone-mark placements: old ({ex('old')}) and new ({ex('new')}); use one",
            f"old at {tone['old'][0][0]}, new at {tone['new'][0][0]}")
    if ja_style["plain"] and ja_style["polite"]:
        for where, s in ja_style["plain"][:10]:
            add(where, "warn", "ja-style-mix", "だ・である調 next to です・ます調: use です・ます in sentences", s)
    return found


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--ban", action="append", default=[], help="word or name that must not appear (repeatable)")
    ap.add_argument("--ban-file", help="file with one banned word or name per line")
    ap.add_argument("--ignore", action="append", default=[], help="rule id to skip (repeatable), e.g. --ignore filler")
    ap.add_argument("--strict", action="store_true", help="exit 1 on warnings too")
    a = ap.parse_args()
    bans = list(a.ban)
    if a.ban_file:
        bans += [l.strip() for l in Path(a.ban_file).read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
    total = Counter()
    for f in a.files:
        if not Path(f).exists():
            print(f"{f}: not found")
            total["error"] += 1
            continue
        try:
            res = [r for r in check(f, bans) if r[3] not in a.ignore]
        except (zipfile.BadZipFile, KeyError, ValueError) as e:
            res = [(f, "-", "error", "unreadable", str(e), "")]
        for path, where, sev, rule, msg, snip in res:
            print(f"{path}: {where}: {sev} [{rule}] {msg}" + (f"\n    «{snip}»" if snip else ""))
            total[sev] += 1
        if not res:
            print(f"{f}: ok")
    print(f"\n{total['error']} error(s), {total['warn']} warning(s) in {len(a.files)} file(s)")
    sys.exit(1 if total["error"] or (a.strict and total["warn"]) else 0)


if __name__ == "__main__":
    main()
