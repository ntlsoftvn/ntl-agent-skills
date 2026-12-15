# Proposal decisions (settled in review; apply unless the user says otherwise)

## Effort and schedule

- Effort is estimated for engineers working with AI agents; this is the default and is **not** mentioned on the slides, and no "traditional" figure is shown.
- One total, stated with its composition: "300 MD = 15 MM (280 MD core + 20 MD extras)". 1 MM = 20 MD.
- The total **includes** a buffer and a technical-risk reserve (expected value of the technical risks). Rounding up to whole MM is part of the buffer, never a separate line. Say this in one muted line under the total.
- Scope and dependency risks (requirement changes, customer approvals) are **change requests**, not reserve.
- The total **excludes** waiting time (cloud contract, hardware delivery, approvals) and PM/BrSE unless the user includes them. Say so.
- Scope split: **core** (needed to go live) and **extras** (hypercare, DR drill, autoscaling, WAF rule set…). Label them "Extras", not "optional extras". Hypercare is shown in the Gantt as an extra row in a lighter colour.
- Phase MD on the roadmap add up exactly to the core total; the extras row shows "extra" (or its MD) and the callout gives both.
- The plan section is called "Plan", not "Roadmap": a timeline with weeks, team and MD per phase, estimated for the team size the user gives ("1 engineer").
- Effort in MD and MM on every slide that shows it.
- Time to go-live in weeks and roughly in months ("~4 months / 17 weeks"); W = week from kick-off.

## Phases

- A new system ships as an **MVP** that the reader can use on its own, then later phases; the last phase may be optional (lighter colour in the Gantt, "optional" on its card). Go / no-go after each phase.
- Each phase states its **outputs** (features, deliverables) and its **outcomes** (what changes for the reader: "every model traced to its exact data", not "lineage table"). Both appear on the phase slide.
- Weeks run on from phase to phase. When one estimate changes, move the later phases and update every place that repeats it: summary stats, option cards, phase cards (weeks and MD), roadmap title ("MVP in 5 weeks"), Gantt, total callout, cost along the roadmap, workbook.

## Web app effort

- Estimate the web app page by page in a workbook sheet: app shell (layout, menu, roles), sign-in pages (sign in, 2-step verification, forgot and reset password, first sign-in, no access), every main page, settings pages (users and roles, reference data, integrations, account), the API behind the admin pages, UI tests. The effort row of the web app takes its total from that sheet.
- The prototype and the estimate cover the same pages; sign-in and settings are part of the scope, not extras.
- Don't put counts that the next review will change ("5 screens") on slides or in the prototype; name the areas instead.


- Infrastructure cost per month per environment (prd, stg) and the total, in the reader's currency only (yen for a Japanese PO), each value with its symbol ("≈ ¥95,000"). Show "≈" values rounded to the reader's usual unit.
- Label: "Reference cost: public price lists, provider quote pending. Incl. 10% VAT, MM/YYYY exchange rate." until a provider quote exists.
- Add "Along the roadmap": which environments run in which weeks, cost per month in each period, and the total during the project.
- Exclusions in an orange callout, e.g. "GPU excluded: separate purchase; GPU prices are volatile now."
- When the customer already runs similar internal tools, deploy the new one the same way (read their infrastructure code: hosting, access control, database, deploy pipeline) and cost that set-up. Describe it generically ("deployed like <customer>'s existing internal tools"), never by the internal tool's name. On a shared database cluster: own database and user, with a risk line on load.
- When the schedule changes, recompute the cost during the project.
- When the proposal also lowers running cost, show the current cost (from the bill, with its month) and the cost after the change side by side: per option in the analysis (sub-columns "current" and "optimised") and as current → new on the cost slide.
- Compare options on the same basis (same sizing, e.g. 1 instance each, no HA) and state that basis once under the table.
- Check that cost figures make sense together: a combination never costs less than one of its parts, and two engines do not cost the same as one unless the slide says why.
- Lean by default: estimate the architecture that is chosen, not scale-up or optional add-on variants; mention that it scales without redesign.

## Wording for the PO reader

- No "bid", "tender" or internal estimating terms; the deck is a proposal.
- Don't name a cloud provider or vendor that is not contracted ("VN Cloud", "in-country cloud provider (not fixed yet)").
- Things the customer buys separately are described as such ("dedicated GPU servers, bought separately"), not as "customer GPUs".
- No people's names (honorifics included), internal tool or team names, review labels ("Fixed:"), bare requirement codes without their label, or notes on how NTL works internally (AI tools, review rounds).
- Production figures (counts, ratios, durations queried from live data) appear only on one evidence slide with the date of the query; titles, KPIs and the roadmap use qualitative wording or "baseline measured in W1–W4".
- Keep internal iteration names out ("Lean architecture", not "Lean+").
- One product name for what is built; a first phase is "<Product> · Phase 1: <part>", not a second platform name.
- Formal register: "current state", "currently", not "today".

## Analysis

- Consider extending the tool the customer already uses before building new, and show its weaknesses with evidence (codebase size, upstream release pace, paid features), not opinion.
- Mark each measured or qualitative result in an analysis table with 〇 positive · △ neutral · ✕ negative (legend wording exactly so, coloured). Put the bare mark in its cell and write the legend with `d.mark_legend`; `d.table` sets each mark in its colour, △ a little larger so the 3 look the same size. Judge each cell on its own: a result with a warning is still △ or ✕, not 〇. Cost cells and cost slides carry numbers only, no marks.
- Name the metric exactly ("p95 latency", "trip time"). A metric not measured for one option reads "Not measured" in its cell; never drop the row or column.
- Include every alternative the reader has mentioned (a product they asked about), with the limitation that rules it out stated in its row.
- Short option names: a letter plus a short name ("C · Open source, self-hosted"); no internal variant codes ("B-V").
- A vendor without a public price is "price on request" or "pricing not published"; never estimate it.
- A matrix of options or products × requirements is the core of the analysis: give each mark a 2–5 word reason in its cell ("✕ no frame link") so the reader does not need the slides around it; move long option descriptions to the appendix or the analysis workbook.
- Requirement fit uses the rating rules in `analysis.md` (〇 meets · △ partly, can be extended in-house, open source only · ✕ does not meet, closed source that only partly meets · – not published), with that legend; measured results keep 〇 positive · △ neutral · ✕ negative.
- Rate the tool the customer already uses as the edition they run, and open-source and paid editions of a product separately.
- Answer "why not buy" and "why not fork the open-source tool" before the reader asks (`analysis.md`).

## Deliverables

- File name `<Project_Words_In_Title_Case>_Proposal_v<X.Y>.pptx`; the cover shows the same name (title case) and version. Companion workbooks: `<Project…>_Estimate_v<X.Y>.xlsx`, `<Project…>_Analysis_v<X.Y>.xlsx`, same version, styled as in `PLUGIN/references/xlsx.md`.
- Companion formats (an HTML slide version, a UI prototype) follow the deck: same numbers, phase names, weeks and wording. After a change, update all of them in the same round and say which were updated.
- When the deck changes wording, names or numbers, update the companion workbook the same way (and the reverse), then re-check both.
