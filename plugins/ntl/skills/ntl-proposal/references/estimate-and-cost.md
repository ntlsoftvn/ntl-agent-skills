# Proposal: effort, phases and cost (settled in review; apply unless the user says otherwise)

General number rules (digits, one currency, symbols, "Reference cost", totals with their composition) are in [`writing.md`](../../ntl-style/references/writing.md) § Numbers; this file adds what is specific to a proposal.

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
- Don't put counts that the next review will change ("5 screens") in the prototype either; name the areas instead.

## Infrastructure cost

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
