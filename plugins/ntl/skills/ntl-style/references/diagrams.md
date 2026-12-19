# Diagrams (SVG, shared)

Architecture overviews, process flows and concept figures for any NTL document. Draw them as hand-written SVG; a generated layout (Graphviz etc.) usually ends up unreadable at slide size.

## Files

- One figure per file: `assets/fig-NN.svg`, where NN is the figure number ("Hình N" in Vietnamese documents). Numbering is continuous within a document; when inserting or removing a figure, rename the later files and update `src`, `alt`, captions and every mention.
- HTML documents reference them with `<img class="dia" src="assets/fig-03.svg" alt="Hình 3">`; the build inlines the SVG so its text uses the page's DejaVu font (opening the HTML directly shows the wrong font — judge figures in the build or the preview).
- For .pptx decks, embed the SVG with a 3× PNG fallback rendered by `NTL_STYLE/scripts/preview_svg.py --scale 3` (never `rsvg-convert`, which substitutes Helvetica when DejaVu is not installed); see `pptx.md`, "Diagrams in decks".

## Drawing conventions

- Root: `<svg viewBox="0 0 700 H" xmlns="http://www.w3.org/2000/svg">` for A4 (700 ≈ the text column); about 1000 wide for 16:9 slides. Choose H to fit the content snugly.
- Every `<text>` sets `font-family="DejaVu Sans, sans-serif"` (`"Verdana, DejaVu Sans, sans-serif"` in an SVG for a .pptx deck). A4 sizes 8–12 (box labels 10–10.5, group titles 12, notes 8.5–9 in muted); on slides text ≥ 14. Multi-line text uses `<tspan x=… dy=…>` with a line step ≈ 1.3 × font size.
- Palette from `brand.md` only: navy `#14264A`/`#1F396D`/`#3B5690`, orange `#F16D22`, orange text `#C9520F`, light background `#F1F4FA`, border `#D5DBE7`, text `#1E2637`, muted `#667085`; tints `#DCE3F0`/`#E9EEF7`/`#FDE7D9` for bands. White text on navy or orange fills.
- Orange marks the one thing to notice (the key step, the new component, the risk zone). Everything else is navy or neutral.
- Boxes and group containers have square corners (no `rx`).
- Arrows are a `<line>` (stroke ≈ 1.6) plus one `<polygon>` per head, never `<marker>`: PowerPoint and WPS draw the SVG themselves and ignore marker `orient` (every head points right, the start head of a two-way arrow is lost). Draw the line with `marker-end` / `marker-start` if that is easier, then run `python3 NTL_STYLE/scripts/svg_arrows.py fig.svg` once: it turns each into line + triangle (tip on the line's end point, line shortened under the head) and removes the markers; `--check` reports files that still use them. `d.diagram` and `preview_svg.py` apply the same change, so a missed file still comes out right.
- End an arrow on the target's outer edge (1 unit outside a box with a 1.6 stroke; on the edge of a fill without stroke) and start it on the source's edge: not inside the box, not short of it. A two-way arrow has a head at each end.
- A labelled arrow is at least the label width + 30 units long, so the label clears both boxes by about 10; label 9 units above a horizontal line (baseline), or 12 units beside a vertical one. Widen the viewBox or move boxes rather than squeeze a label between them. Dashed lines for optional or legacy paths.
- Sizing text: DejaVu Sans is wide — estimate ≈ 0.6 × font size per character (≈ 0.65 bold) and keep ≥ 8 units of padding inside boxes; Vietnamese diacritics need ≥ 4 units vertically.
- When a diagram mixes existing and new parts, add a legend: navy = existing, orange = new.
- A note about one box goes inside that box (a second, muted line), not as a floating note beside it.
- Architecture diagrams: high level (one box per service or group), label every arrow with what flows ("pull jobs (TLS)") beside the line, offset so the line never runs through the text, put a one-line legend or note for anything not obvious (e.g. "provider not fixed yet").

## Check

`python3 NTL_STYLE/scripts/preview_svg.py assets/fig-03.svg [--out DIR] [--scale 2]` renders PNGs with the DejaVu fonts; read them and look for text overflowing or touching box edges, overlapping labels, labels crossed by their own arrow or touching a box, arrows that miss their target or stop inside it, heads pointing the wrong way, and centring. Then check the figure in the built document (not split across a page break, readable at the final size).
