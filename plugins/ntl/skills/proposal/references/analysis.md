# Build or buy: the product analysis (settled in review; apply unless the user says otherwise)

The analysis that comes before a build-or-buy proposal: what the customer needs, whether existing products meet it, and therefore whether to build. It is the Analysis section of the deck (`structure.md`, variant "new system, build or buy"), or, when the reader wants it on its own (to decide before any plan or cost), a **companion analysis workbook** (`<Project…>_Analysis_v<X.Y>.xlsx`, style in [`xlsx.md`](../../../references/xlsx.md)) with the deck's Analysis section kept to 2–3 slides that point to it. Every rule below applies to both, unless a section says otherwise.

## Scope of the analysis

- The workbook answers 3 things in this order: the customer's requirements → do the existing products meet them → conclusion. Nothing else: no options A–H, no effort, roadmap, cost or architecture design. "Scope, plan and cost follow once <customer> confirms the requirements and the conclusion" is the next step.
- Name the target once and keep it: one product name for what is built ("<Customer> MLOps Platform"), and the part analysed now as a phase of it ("<Customer> MLOps Platform · Phase 1: Data management"). No second "platform" inside the first; no working names ("lean architecture").
- State the scope on 2 levels when the analysis covers only part of the target: the long-term target, and what this analysis covers. Say that the other parts are assessed when they start, so the reader does not ask why full-suite products were not compared.
- A recommended direction, if the user wants one, is a short high-level picture ("link the existing tools through one new platform"), not a design: no component lists, no tool names for steps the customer has not defined, optional parts drawn as optional.

## Requirements

- Derive the requirements from the customer's own workflow document, step by step, not only from the pain points; give the page of the source for each. Check that every step of every loop or stage is covered, the start and end of each loop included.
- Number them R01, R02, … in reading order, with no area prefixes. Group them into a few areas (about 6) for the overview.
- Write each requirement as a full sentence of what the customer must be able to do, in the reader's words. "Why it matters" quotes the customer's own phrasing (in the original language in that language's version); do not invent a reason ("annotation is the bottleneck") the customer has not given.
- Spell out abbreviations and internal terms on first use (bounding box (bbox), ground truth, precision / recall review), and define a domain term in a note when a translation could get it wrong.
- Where the source document is vague, write the requirement as an assumption; where it contradicts itself (a cycle given as monthly on one page and every 4 months on another), note it and ask.
- Describe the customer's current state per step (what they use, what is manual), read from their documents or code, marked "to be confirmed".

## Products

- Include the tool the customer already uses as the first, baseline column, rated as the edition they actually run (ask which: self-hosted community, online, enterprise).
- Include every product the reader has mentioned, and the open-source tools a reviewer would expect, with the limitation that rules each out stated in its row.
- Consider extending the tool the customer already uses before building new, and show its weaknesses with evidence (codebase size, upstream release pace, paid features), not opinion.
- Rate open-source and paid editions as separate columns ("DataLens", "DataLens Enterprise"), and say in the column header which one it is. Never rate a product by its strongest edition under its plain name.
- Rate every product on every requirement; an area mark is derived from the requirement marks, never set by hand.
- Price in plain words on the decision sheets: "Free, open source", "Paid, on quote", "From $39 / month". Licence names (Apache-2.0) belong in the detail sheet. A price the vendor does not publish is "Paid, on quote"; drop an old price once the page no longer shows it.
- Check vendor pages at writing time; keep the URL and the check date in the detail sheet.

## Rating rules

| Mark | Meaning |
|---|---|
| 〇 | Meets the requirement as it is |
| △ | Partly met; can be extended in-house. Open source only: the missing part can be built on its code |
| ✕ | Does not meet. A closed-source product (paid edition, SaaS) that only partly meets it is ✕, with "; closed source" in its reason |
| – | Not published by the vendor |

- Each cell of the detail matrix has the mark and a 2–5 word reason ("✕ no frame link", "△ manual export"). The overview matrix shows marks only.
- Count "Requirements met" (〇) per product, and, when the reader wants a ranking, a "Score (〇 = 2, △ = 1, ✕ = 0; of 2N)" row; state the scale in a note. An area counts as met only when every requirement in it is met; say so when the overview counts areas and the detail counts requirements.
- Add a **"Best available"** column (the best mark per requirement across all products) to show that even combining products leaves gaps.
- Keep the ratings consistent:
  - a capability done in another tool is not credited to the product (labelling done in the annotation tool is not a 〇 for the viewer that opens its results);
  - a requirement cannot be 〇 when the requirement it depends on is ✕ (no reuse of dataset versions without dataset versions);
  - a feature that needs a paid add-on (cloud media, SSO) lowers the open-source edition's marks wherever it matters;
  - the conclusion and the marks agree ("no product meets R16" means no 〇 in row R16).
- Before delivering, review the top-scoring product cell by cell for over-rating, and say that the line between △ and ✕ for open source is a judgement.

## Options and measured results in the deck

Slide form (Mark table, Option cards, Numbered argument; legend, highlighted row, "Not measured", numbers only in cost cells) is in the slides skill (`PLUGIN/skills/slides/references/layouts.md`). For the analysis also:

- Short option names: a letter plus a short name ("C · Open source, self-hosted"); no internal variant codes ("B-V").
- The matrix of options or products × requirements is the core of the analysis: give each mark a 2–5 word reason in its cell ("✕ no frame link") so the reader does not need the slides around it; move long option descriptions to the appendix or the analysis workbook.
- Legends: requirement fit uses the rating rules above with their legend; measured or qualitative results (latency, effort to run, fit with current tools) use "〇 positive · △ neutral · ✕ negative", exactly so.
- Name the metric exactly ("p95 latency", "trip time"); never drop the row or column of an option that was not measured.
- A vendor without a public price is "price on request" or "pricing not published" in the deck ("Paid, on quote" on the workbook's decision sheets); never estimate it.

## Arguments the reader will ask for

Put each answer in one sentence in the Summary, with the detail in the detail sheet:

- **Why not buy (and extend):** the closest products replace the tool the customer runs, and the closed-source ones cannot be extended; the missing part is the core of the customer's workflow.
- **Why not fork an open-source tool** (the one in use, or the top scorer): forking is building, inside another team's code. The tool covers the part around the core, not the core (most requirements would be new code); what must be added is often what the vendor sells in its paid edition, so it will never be accepted upstream; every upstream release must be merged and retested; the tool's architecture (own database, local media, no access control) does not fit the customer's environment.
- **Use it alongside instead:** keep the core in the customer's own platform and use the open-source tool unmodified next to it (a viewer reading a dataset version), so it can be dropped or replaced at any time. This is a design commitment: confirm it with the user before writing it into a proposal.

## Workbook structure

| Sheet | Part | Content |
|---|---|---|
| Cover | | As in `xlsx.md` |
| Contents | | One row per sheet: link, what it holds, "For the decision" or "Reference" |
| Summary | decision | One sentence per row: requirements, products reviewed, result, why not buy, why not fork, conclusion |
| Product comparison | decision | Top: the products (name, type, price in plain words, link). Below: the conclusion in one orange line, a one-line reading guide, the legend, the overview matrix (areas × products, marks only) with "Best available" |
| Detail – Requirements | reference | Current state per step, then the requirements (ID, area, requirement, what counts as met, why it matters, source page) |
| Detail – Ratings | reference | Full matrix: requirements × products, mark + reason, the count and score rows, rating rules and check dates in notes |
| Detail – Products, sources | reference | Strengths and limits per product (with licence and deployment facts), why existing products are not enough (one row per argument), sources with dates |
| Revision history | | As in `xlsx.md` |

- Notes for reference (check dates, sources, how an edition was rated) live in the detail sheets only; the decision sheets carry the message, the legend and the matrix.
- Role-play the reader before delivering: read the decision sheets as the PO, cut repetition and anything they will not act on, and add the answer to the question they will surely ask.
- One build script writes every language version and every variant (a full analysis and a narrower one) from the same ratings, so the marks never differ between files.
