# Proposal deck structure

Default: **11 slides** for a technical proposal (migration, new system, re-platforming) read by a PO or a customer manager. Layouts, deck rules and example code are in the slides skill (`PLUGIN/skills/slides/references/layouts.md`); this file says which slides a proposal has. Budgets set by NTL reviewers: problems ≤ 2 slides, solution ≤ 2 (one high level, one low level), estimate + schedule + team on **1** slide, infrastructure cost on **1** slide.

| # | Section | Slide | Content | Layout |
|---|---|---|---|---|
| 1 | Intro | Cover | Kicker `NTL SOFTWARE · PROPOSAL`, project name (title case), one-line subtitle ("From X to Y: challenges, solution, roadmap and cost"), `Version X.Y · MM/YYYY` | Cover |
| 2 | Intro | Agenda | Numbered sections with their start page | Agenda |
| 3 | Intro | Summary | 3 cards: Context / Goal / Scope (one or two lines each); 3 big stats: total effort (MM + MD), time to go-live, monthly infrastructure cost | Summary |
| 4 | Context | Current architecture | High-level diagram of the current system + 4 numbered points (what matters for the change) | Diagram + numbered points |
| 5 | Challenges | Challenges 1/2: <headline> | Table: what is currently used → the issue in the target | Fact table |
| 6 | Challenges | Challenges 2/2: watch-outs | 2 cards: Technical / Operations and scope, 3–4 bullets each | Two cards |
| 7 | Solution | Solution: <name> architecture | Target diagram + 4 numbered points + a note ("Scales without redesign: …") | Diagram + numbered points |
| 8 | Solution | Solution: key technical points | 6 cards (2 rows × 3): how each challenge is solved | Card grid |
| 9 | Plan and cost | Plan: timeline, team and effort | Gantt in 4-week blocks with a line per week, team per phase, MD per phase; callout "Total effort: X MD = Y MM (A MD core + B MD extras)"; one muted line on what is included/excluded | Plan |
| 10 | Plan and cost | Infrastructure cost | Environment table (one currency); "Reference cost: …" line; "Along the roadmap" note (cost per period and during the project); exclusions callout; breakdown bar chart | Cost |
| 11 | Assumptions and risks | Assumptions and key risks | 2 cards: assumptions (bullets) / technical risks → mitigation | Two cards |

When the plan has phases (MVP, then later phases), add **Plan: what each phase delivers and achieves** before the roadmap: 1 card per phase with its weeks and MD, "Delivers" (what is built) and "Outcome for <reader>" (what changes for them). Layout: Phase cards.

## Variant: new system, build or buy

For a new tool or platform where the reader must first accept that it should be built (no existing system to migrate). About **20 slides**; the flow is Problems → Analysis → Solution → Plan. Budgets: problems ≤ 3, analysis ≤ 6, solution ≤ 4, plan and cost ≤ 3.

| Section | Slides | Content |
|---|---|---|
| Intro | Cover, Agenda, Summary | Summary: 3 cards Problem / Analysis / Proposal; 3 stats: licence fees, MVP effort (MM + MD), infrastructure per month |
| Problems | Current flow; problems; evidence (optional) | Diagram + numbered points for the current flow, breaks in orange; Fact table problem → impact; production figures only on an Evidence slide |
| Analysis | Requirements; options; options × requirements; closest options; conclusion | Numbered requirements (6 is typical) derived from the problems; every option considered, including "extend the tool already in use" and building new (Fact table); Mark tables of options × requirements; Option cards for the 3–4 closest; Numbered argument for why the proposal wins. Rules in `analysis.md` |
| Analysis (with an analysis workbook) | Requirements; products × requirements; conclusion | When the analysis is a companion workbook (`analysis.md`), the deck keeps 2–3 slides: the requirement areas, the overview matrix with a 2–5 word reason in each cell, and the conclusion with the answers to "why not buy" and "why not fork"; the detail stays in the workbook |
| Solution | Architecture; inside the platform; key technical points; screens (optional) | Target diagram with the new part in orange; 4–5 numbered points; cards that map each requirement to how it is met |
| Plan and cost | What each phase delivers and achieves; Plan (timeline, team, effort); Infrastructure cost | As in the default structure; the cost slide shows current → new when the proposal also cuts cost |
| Assumptions and risks | Assumptions and key risks | As in the default structure |
| Q&A (optional) | 1 slide per group of questions | When the reader has already asked questions (a thread, a review): answer each one, "Q&A 1/4: long-term quality and operations load"; check that every question is answered before sending |
| Appendix | Option details; sources | Each vendor fact with its source and the date it was checked |

Section headers for the pptx sections: Intro · Context · Challenges · Solution · Plan and cost · Assumptions and risks.

## Writing each slide

As in the slides skill (`pptx-deck.md` § Writing each slide, `layouts.md` § Deck rules); the numbers follow `estimate-and-cost.md`, the wording `wording.md`.
