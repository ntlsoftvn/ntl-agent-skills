# HTML version of a .pptx deck

The same deck as HTML for a web slide viewer (e.g. the claude.ai slides viewer): one HTML file per slide, a shared `deck.css` and a `deck.json` with the order and sections. It is generated from the CONTENT block of the deck's `build_deck.py`, so the numbers are never edited in 2 places.

## Build

1. Copy `examples/build_or_buy_html.py` (the HTML version of `examples/build_or_buy_deck.py`, one `build()` entry per layout of [`layouts.md`](layouts.md)) next to `build_deck.py` and adapt its `build()` to the slides of the deck: one `(id, section, title, body)` tuple per slide, in the order of the .pptx. The cover is `("cover", "Intro", None, None)`; the agenda `("agenda", "Intro", "Agenda", None)` is filled from the sections.
2. Build the bodies with the helpers of `NTL_STYLE/scripts/ntl_html_slides.py`, which match the components of `ntl_deck.py`: `cards`, `stats`, `steps` (numbered points), `table`, `grid` (tables with result marks), `legend`, `gantt`, `bars`, `diagram`. The module writes the cover, titles, orange rule, footer and `N / total`, and the classes come from `NTL_STYLE/assets/html_slides.css`.
3. `python3 <deck>_html.py build_deck.py <out_dir> [diagram_dir] --png` writes `slides/<id>.html`, `deck.css`, `deck.json`, `img/`, `index.html` (all slides with the DejaVu fonts, for a local check) and `preview/` (one PNG per slide and `sheet.png`; needs Chrome, and Pillow for the per-slide PNGs). It stops with `⚠` lines on the problems below.

## Rules

- The HTML slides look like the .pptx: Verdana first (DejaVu Sans as the fallback, same metrics), content titles sized with `ntl.title_size` as in the .pptx (px = 2 × pt on a 1920 px slide), the same highlighted row (`d.table(..., pick=i)` ↔ `grid(..., pick=i)`), the same column alignment and the same Gantt labels.
- Result marks are the characters 〇 △ ✕ in the same colours and with the same size per mark as the .pptx (`ntl.MARK_SCALE`, △ larger). A viewer that allows only text in `<table>` cells gets mark tables as one CSS grid per row (`grid()`, `.gt .r`), each mark a `<p>` straight in its cell with no wrapper element; the legend is written the same way (`legend()`).
- Shapes such as the cover triangles are inline `<svg>`, never CSS `clip-path` (`brand.md`).
- Every tag is closed once (a stray `</div>` can make a slide unreadable in the viewer) and a slide stays within the viewer's element limit (200 in the claude.ai slides viewer); the build checks both, and old mark spellings (○ ×).

## Check

1. Put each .pptx slide (from `render.sh`) next to its HTML slide (from `preview/`) and look at every pair: same text, numbers, highlights and marks; nothing cut off.
2. After publishing, look at the slides in the viewer as well, not only the local preview.
3. After a change to the CONTENT block, rebuild both formats in the same round and say which were updated.
