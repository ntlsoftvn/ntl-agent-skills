"""Example NTL proposal deck, "new system, build or buy" variant (19 slides: problems, analysis, solution, plan),
built on PLUGIN/scripts/ntl_deck.py. Copy this file into the work folder, replace the CONTENT block, then:
    python3 build_or_buy_deck.py <out.pptx> [diagram_dir]
diagram_dir holds current.png, target.png and platform.png; missing files become placeholder boxes.
Tables mark results with ○ positive · △ neutral · × negative, coloured by colour_symbols(); cost rows carry numbers only.
All content below is fictional sample text.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PLUGIN = os.environ.get("NTL_PLUGIN") or next(
    p for p in (os.path.abspath(os.path.join(HERE, "..", "..", "..")), os.path.abspath(os.path.join(HERE, "..", "common")))
    if os.path.exists(os.path.join(p, "scripts", "ntl_deck.py")))
sys.path.insert(0, os.path.join(PLUGIN, "scripts"))
import ntl_deck as ntl  # noqa: E402

H = ntl.H
OUT = sys.argv[1] if len(sys.argv) > 1 else "Northwind_Maintenance_Platform_Proposal_v0.1.pptx"
IMG = sys.argv[2] if len(sys.argv) > 2 else HERE

# ============================== CONTENT ==============================
C = dict(
    project="Northwind Maintenance Platform",
    subtitle="A single place for maintenance requests, assets and contractors across 40 buildings: problems, options, solution and plan",
    version="0.1", date="12/2026",
    summary=[
        ("Problem", "Requests are tracked in mailboxes and spreadsheets; nothing is measured"),
        ("Analysis", "6 options analysed: only a new platform meets all 6 requirements"),
        ("Proposal", "Build a maintenance platform that works with the existing accounting system"),
    ],
    stats=[("$0", "licence fees"), ("2.5 MM", "MVP effort (50 MD)"), ("≈ $85", "infrastructure per month")],
    current=[
        ("No single intake", "Requests arrive by phone and e-mail; some are lost"),
        ("Manual copying", "Coordinators copy each request into a regional spreadsheet"),
        ("No asset history", "Repairs are not linked to the equipment they concern"),
        ("Untracked contractors", "Dispatch by phone; no record of response time"),
        ("Manual owner reports", "Compiled by hand each month from several files"),
    ],
    needs=[
        ("Single request intake", "Every request recorded once, with its building and unit", "Phone notes and e-mails"),
        ("SLA tracking", "Response and fix times measured per priority", "Not measured"),
        ("Asset history", "Each repair linked to the equipment it concerns", "Not recorded"),
        ("Mobile job sheets", "Technicians update jobs and photos on site", "Paper, re-typed later"),
        ("Contractor dispatch", "Jobs sent with scope, photos and deadline", "By phone"),
        ("Owner reporting", "Monthly cost and SLA figures per building", "Compiled manually"),
    ],
    options=[
        ("A", "Keep the shared mailbox and spreadsheets, with stricter conventions", "No build"),
        ("B", "Extend the IT helpdesk tool already in use", "Extend"),
        ("C", "Commercial maintenance software (SaaS)", "Purchase"),
        ("D", "Low-code platform with custom forms", "Configure"),
        ("E", "Open-source maintenance software, self-hosted", "Adopt and adapt"),
        ("F", "New maintenance platform, integrated with accounting", "Build"),
    ],
    extend=[
        ("Single request intake", "○", "E-mail and web intake available"),
        ("SLA tracking", "△", "SLA timers per queue; no per-building priorities"),
        ("Asset history", "×", "Assets are IT devices only; no building equipment model"),
        ("Mobile job sheets", "×", "No offline mobile app; agents work in a browser"),
        ("Contractor dispatch", "×", "External users need a paid seat each"),
        ("Owner reporting", "△", "Reports per queue; cost data not available"),
    ],
    products=[
        ("SaaS product 1", "○", "○", "○", "○", "△", "△", "Per user / month"),
        ("SaaS product 2", "○", "△", "○", "○", "○", "×", "Not published"),
        ("Low-code platform", "○", "△", "△", "△", "×", "△", "Per user / month"),
        ("Open-source product", "○", "△", "○", "△", "×", "△", "Free"),
    ],
    products_head=["Product", "Intake", "SLA", "Assets", "Mobile", "Contractors", "Accounting", "Price"],
    matrix=[
        ("A Mailbox + sheets", "△", "×", "×", "×", "×", "△", "○", "○"),
        ("B Helpdesk tool", "○", "△", "×", "×", "×", "△", "○", "○"),
        ("C SaaS product", "○", "○", "○", "○", "△", "△", "×", "○"),
        ("D Low-code", "○", "△", "△", "△", "×", "△", "△", "△"),
        ("E Open source", "○", "△", "○", "△", "×", "△", "△", "△"),
        ("F New platform", "○", "○", "○", "○", "○", "○", "○", "×"),
    ],
    matrix_head=["Option", "Intake", "SLA", "Assets", "Mobile", "Contractors", "Reports", "Upkeep", "Fast start"],
    close=[
        ("B · Helpdesk tool", H["navy2"], ["+ Already in use; staff trained", "− No building equipment model", "− Paid seat per contractor", "− No mobile job sheets"]),
        ("C · SaaS product", H["navy2"], ["+ Mature; fast to start", "− Data held outside Northwind", "− Licence grows with users", "− Accounting link custom"]),
        ("E · Open source", H["navy2"], ["+ No licence; self-hosted", "− Contractor portal missing", "− Upgrades merged by Northwind", "− Small community"]),
        ("F · New platform", H["orange"], ["+ Meets all 6 requirements", "+ Data stays in Northwind's AWS", "+ No licence; ≈ $85 / month", "− Build effort: 2.5 MM for the MVP"]),
    ],
    evidence=[
        ("Contractors are the largest gap", "Only a new platform covers dispatch without a paid seat per contractor."),
        ("Asset history needs a building model", "Helpdesk tools model IT devices, not lifts, pumps and boilers."),
        ("Licence cost grows with every user", "SaaS and low-code prices are per user; 120 users expected by year 2."),
        ("Accounting integration is custom in every option", "No product connects to the accounting system out of the box."),
        ("The platform follows Northwind's processes", "Priorities, SLAs and owner reports match the current contracts."),
    ],
    solution=[
        ("Single intake", "Web form and e-mail; every request recorded once"),
        ("Assets and history", "Equipment per building; every repair linked"),
        ("SLAs measured", "Response and fix times per priority"),
        ("Mobile job sheets", "Technicians update jobs and photos on site"),
        ("Accounting link", "Invoices read from the accounting system"),
    ],
    platform=[
        ("Web app and API", "1 EC2 instance, as for Northwind's internal tools"),
        ("Single API entry point", "Used by the web app, mobile app and reports"),
        ("Dedicated database", "Managed PostgreSQL with daily backups"),
        ("Dedicated S3 bucket", "Photos and report exports"),
        ("Access and deploys", "HTTPS via CloudFront; automated deploys"),
    ],
    points=[
        ("One request record", "Phone, e-mail and web merged"),
        ("Priorities and SLAs", "Timers per contract priority"),
        ("Equipment register", "Imported from the current lists"),
        ("Offline job sheets", "Synced when back online"),
        ("Owner reports", "Generated monthly per building"),
        ("Roles and audit", "Every change recorded with its user"),
    ],
    phases=[  # (name, team, from_week, to_week, MD, colour?, optional?)
        ("MVP · design and validation", "2 engineers", 1, 1, 6, H["navy3"]),
        ("MVP · API, data model", "2 engineers", 2, 3, 12),
        ("MVP · web app, sign-in", "2 engineers", 2, 5, 16),
        ("MVP · mobile job sheets", "2 engineers", 4, 5, 10),
        ("MVP · reports, go-live", "2 engineers", 6, 6, 6),
        ("Phase 2 · contractors, SLAs", "2 engineers", 7, 8, 16, H["orange"]),
        ("Phase 3 · maintenance planning", "2 engineers", 9, 9, 8, None, True),
    ],
    outcomes=[
        ("MVP", "W1–W6 · 50 MD", H["orange"],
         ["Web app with sign-in and roles", "Request intake: web form and e-mail", "Equipment register per building",
          "Mobile job sheets with photos", "Monthly owner reports", "Deployed in Northwind's AWS"],
         ["No request is lost", "Every repair linked to its equipment", "Owner reports without manual work",
          "Response times measured from day 1"]),
        ("Phase 2 · contractors", "W7–W8 · 16 MD", H["navy2"],
         ["Contractor portal: jobs, photos, deadlines", "SLA alerts before a deadline is missed", "Invoices matched to jobs"],
         ["Contractor response times measured", "Fewer missed SLAs", "Cost per building visible"]),
        ("Phase 3 · planning", "W9 · 8 MD · optional", H["navy2"],
         ["Planned maintenance calendar", "Repeat-failure report per equipment"],
         ["Repairs planned before failures", "Replacement decisions based on history"]),
    ],
    total="MVP 50 MD = 2.5 MM; with Phase 2 (16) and Phase 3 (8): 74 MD = 3.7 MM",
    total_note="Preliminary estimate, to be confirmed once Northwind selects an option. Includes buffer and risk reserve; "
               "excludes Northwind review time. Go / no-go decision after each phase. W = week from kick-off.",
    cost=[("Compute: 1 EC2 instance (t4g.medium)", "≈ 33"), ("Database: PostgreSQL (RDS, small)", "≈ 20"),
          ("S3 photos, exports (500 GB)", "≈ 13"), ("CloudFront: HTTPS", "≈ 7"),
          ("Deploy pipeline, logs, backups", "≈ 10"), ("E-mail notifications", "≈ 2"), ("Total", "≈ 85")],
    cost_note="AWS price list, Tokyo, excl. tax, 12/2026. Same set-up as Northwind's internal tools.",
    cost_plan=["W1–W2: set-up, negligible cost", "W3–W9: ≈ $85 / month", "Total over the project: ≈ $140"],
    cost_excl="mobile devices, accounting system licences.",
    chart=dict(labels=["Compute", "Database", "S3", "Other", "CloudFront", "E-mail"], values=[33, 20, 13, 10, 7, 2]),
    assumptions=["Accounting system offers read access to invoices",
                 "Equipment lists provided per building in week 1",
                 "Web app, API, database and S3 bucket in Northwind's AWS, deployed like its existing internal tools",
                 "NTL team: 2 engineers",
                 "Phase 2 and 3 scope confirmed at each go / no-go"],
    risks=[("Equipment lists incomplete", "import what exists; complete on first visit"),
           ("Technicians keep using paper", "offline job sheets; pilot in 1 region first"),
           ("Accounting access delayed", "CSV import as fallback"),
           ("Contractors reluctant to use a portal", "e-mail links that need no account")],
    appendix=[
        ("Helpdesk tool: IT assets only", "Vendor documentation, asset module (checked 12/2026)"),
        ("Helpdesk tool: paid external seats", "Vendor price list (checked 12/2026)"),
        ("SaaS product 1: per-user pricing", "Vendor price list (checked 12/2026)"),
        ("SaaS product 2: pricing not published", "Vendor site, contact sales (checked 12/2026)"),
        ("Open-source product: no contractor portal", "Project documentation and issue tracker (checked 12/2026)"),
    ],
)
TITLES = dict(
    problems1="Problems 1/2: requests are tracked by hand and nothing is measured",
    problems2="Problems 2/2: 6 requirements the current setup cannot meet",
    problems2_note="Based on interviews with coordinators and technicians in 3 regions (11/2026).",
    analysis1="Analysis 1/6: 6 options, from keeping spreadsheets to building new",
    analysis2="Analysis 2/6: extending the helpdesk tool leaves 3 gaps",
    analysis2_head=["Requirement", "Tool", "Findings (sources: Appendix)"],
    analysis2_note=("Helpdesk strengths we retain: ", "IT requests stay where they are; single sign-on reused."),
    analysis3="Analysis 3/6: no product covers contractors and the accounting link",
    analysis4="Analysis 4/6: only a new platform meets all 6 requirements",
    analysis5="Analysis 5/6: strengths and weaknesses of the closest options",
    why="Analysis 6/6: why a new platform is the better choice",
    solution1="Solution: a maintenance platform for every building",
    solution2="Solution: inside the platform",
    roadmap="Plan: MVP in 6 weeks with 2 engineers",
    cost="Infrastructure cost: ≈ $85 per month",
    appendix="Appendix: findings and sources",
    reader="Northwind",
)
# =====================================================================

TOTAL = 19
d = ntl.create_deck(project=C["project"], doc_type="Proposal", version=C["version"], date=C["date"], total=TOTAL)
X0, XW, Y0, px, pt = d.X0, d.XW, d.Y0, d.px, d.pt
cw2, cw3 = (XW - px(28)) / 2, (XW - 2 * px(24)) / 3
cw4 = (XW - 3 * px(20)) / 4
T = TITLES

d.cover(title=C["project"], subtitle=C["subtitle"])

d.agenda([("Summary", 3), ("Problems", 4), ("Analysis", 6),
          ("Solution", 12), ("Plan and cost", 15), ("Assumptions and risks", 18), ("Appendix", 19)])

s = d.content("Intro", "Summary")
for i, (t, body) in enumerate(C["summary"]):
    x, y, top = X0 + i * (cw3 + px(24)), 2.15, H["orange"] if i == 2 else H["navy2"]
    d.card(s, x, y, cw3, 2.0, f"ov-{i}", top)
    d.txt(s, t, x=x + 0.25, y=y + 0.36, w=cw3 - 0.5, h=0.4, size=pt(26), bold=True, color=H["navy2"])
    d.txt(s, body, x=x + 0.25, y=y + 0.98, w=cw3 - 0.5, h=0.9, size=pt(21))
d.stats(s, C["stats"])

# ---------- Problems
s = d.content("Problems", T["problems1"])
d.image(s, os.path.join(IMG, "current.png"), x=X0, y=Y0, w=8.2, h=4.76, name="current-diagram")
d.numbered(s, C["current"], step=1.0, title_size=pt(18), text_size=pt(15))

s = d.content("Problems", T["problems2"])
d.table(s, ["Requirement", "Why it matters", "Current state"], C["needs"], col_w=[3.6, XW - 7.4, 3.8], row_h=0.66, size=pt(17))
d.txt(s, T["problems2_note"],
      x=X0, y=6.3, w=XW, h=0.4, size=pt(14), color=H["muted"])

# ---------- Analysis
s = d.content("Analysis", T["analysis1"])
d.table(s, ["", "Option", "Approach"], C["options"], col_w=[0.7, 8.6, XW - 9.3], row_h=0.56, size=pt(18))

import copy
SYM_RGB = {"○": "1E8E3E", "◯": "1E8E3E", "△": "D99A00", "×": "D93025"}
BIG = {"○": "◯"}


def colour_symbols(gf):
    from pptx.dml.color import RGBColor
    from pptx.util import Pt
    for row in list(gf.table.rows)[1:]:
        for cell in row.cells:
            for para in cell.text_frame.paragraphs:
                runs = list(para.runs)
                if len(runs) != 1 or runs[0].text[:1] not in SYM_RGB:
                    continue
                run, text = runs[0], runs[0].text
                if len(text) > 1:
                    tail = copy.deepcopy(run._r)
                    run._r.addnext(tail)
                    para.runs[1].text = text[1:]
                run.text = BIG.get(text[0], text[0])
                run.font.color.rgb = RGBColor.from_string(SYM_RGB[text[0]])
                run.font.bold = False
                run.font.size = Pt(18)


def legend_lines(s, lines, y, size):
    import copy, re
    from pptx.util import Pt
    from pptx.dml.color import RGBColor
    shape = d.txt(s, lines[0], x=X0, y=y, w=XW, h=0.3 * len(lines), size=size, color=H["muted"])
    tf = shape.text_frame
    first = tf.paragraphs[0]
    for line in lines[1:]:
        el = copy.deepcopy(first._p)
        tf._txBody.append(el)
        para = tf.paragraphs[-1]
        for r in para.runs[1:]:
            r._r.getparent().remove(r._r)
        para.runs[0].text = line
    for para in tf.paragraphs:
        para.space_before = Pt(0)
        para.space_after = Pt(4)
        text = "".join(r.text for r in para.runs)
        base = para.runs[0]
        for r in para.runs[1:]:
            r._r.getparent().remove(r._r)
        parts = [x for x in re.split(r"([○△×])", text) if x]
        base.text = BIG.get(parts[0], parts[0])
        for part in parts[1:]:
            el = copy.deepcopy(base._r)
            para._p.append(el)
            run = para.runs[-1]
            run.text = BIG.get(part, part)
            run.font.color.rgb = RGBColor.from_string(SYM_RGB[part]) if part in SYM_RGB else RGBColor.from_string(H["muted"].lstrip("#")) if isinstance(H["muted"], str) else H["muted"]
            if part in SYM_RGB:
                run.font.bold = False
        if parts[0] in SYM_RGB:
            base.font.color.rgb = RGBColor.from_string(SYM_RGB[parts[0]])
            base.font.bold = False
    return shape


def symbol_legend(shape, text):
    import copy, re
    from pptx.dml.color import RGBColor
    para = shape.text_frame.paragraphs[0]
    base = para.runs[0]
    for r in para.runs[1:]:
        r._r.getparent().remove(r._r)
    parts = [x for x in re.split(r"([○△×])", text) if x]
    base.text = BIG.get(parts[0], parts[0])
    for part in parts[1:]:
        el = copy.deepcopy(base._r)
        para._p.append(el)
        run = para.runs[-1]
        run.text = BIG.get(part, part)
        if part in SYM_RGB:
            run.font.color.rgb = RGBColor.from_string(SYM_RGB[part])
            run.font.bold = False
    if parts[0] in SYM_RGB:
        base.font.color.rgb = RGBColor.from_string(SYM_RGB[parts[0]])
        base.font.bold = False

s = d.content("Analysis", T["analysis2"])
colour_symbols(d.table(s, T["analysis2_head"], C["extend"], col_w=[3.2, 1.0, XW - 4.2], row_h=0.66, size=pt(16)))
d.box(s, X0, 6.2, XW, 0.5, "note", "extend-note",
      d.lead(*T["analysis2_note"], H["navy"]), size=pt(15))

s = d.content("Analysis", T["analysis3"])
colour_symbols(d.table(s, C["products_head"], C["products"],
        col_w=[2.6, 1.05, 0.9, 1.05, 1.05, 1.75, 1.6, XW - 10.0], row_h=0.6, size=pt(16)))
legend_lines(s, ["○ yes · △ partly · × no", "Vendor pages checked 12/2026 (Appendix)."], y=6.05, size=pt(14))

s = d.content("Analysis", T["analysis4"])
colour_symbols(d.table(s, C["matrix_head"], C["matrix"],
        col_w=[2.5, 1.0, 0.85, 1.0, 1.0, 1.75, 1.15, 1.1, XW - 10.35], row_h=0.5, size=pt(15)))
legend_lines(s, ["○ meets · △ partly or manually · × does not",
                 "Upkeep: low licence or maintenance effort · Fast start: usable with little or no development"], y=6.02, size=pt(14))

s = d.content("Analysis", T["analysis5"])
for i, (t, top, items) in enumerate(C["close"]):
    x = X0 + i * (cw4 + px(20))
    d.card(s, x, Y0, cw4, 3.9, f"cl-{i}", top)
    d.txt(s, t, x=x + 0.2, y=Y0 + 0.28, w=cw4 - 0.4, h=0.5, size=pt(20), bold=True, color=H["navy2"])
    d.txt(s, "\n".join(items), x=x + 0.2, y=Y0 + 0.95, w=cw4 - 0.35, h=2.8, size=pt(16), space_after=10)

s = d.content("Analysis", T["why"])
for i, (t, body) in enumerate(C["evidence"]):
    y = Y0 + i * 1.02
    d.oval(s, X0, y + 0.08, 0.5, 0.5, fill=H["orange"] if i == 4 else H["navy2"], line=H["orange"] if i == 4 else H["navy2"])
    d.txt(s, str(i + 1), x=X0, y=y + 0.08, w=0.5, h=0.5, size=14, bold=True, color=H["white"], align="center", valign="middle")
    d.txt(s, t, x=X0 + 0.75, y=y, w=XW - 0.75, h=0.42, size=pt(20), bold=True, color=H["navy2"])
    d.txt(s, body, x=X0 + 0.75, y=y + 0.42, w=XW - 0.75, h=0.48, size=pt(16))

# ---------- Solution
s = d.content("Solution", T["solution1"])
d.image(s, os.path.join(IMG, "target.png"), x=X0, y=Y0, w=8.4, h=4.87, name="target-diagram")
d.numbered(s, C["solution"], x=9.55, step=1.0, w=2.95, color=H["orange"], title_size=pt(18), text_size=pt(15))

s = d.content("Solution", T["solution2"])
d.image(s, os.path.join(IMG, "platform.png"), x=X0 + 0.7, y=Y0, w=6.89, h=4.81, name="platform-diagram")
d.numbered(s, C["platform"], x=9.55, step=1.0, w=2.95, color=H["orange"], title_size=pt(18), text_size=pt(15))

s = d.content("Solution", "Solution: key technical points")
for i, (t, body) in enumerate(C["points"]):
    col, row = i % 3, i // 3
    x, y = X0 + col * (cw3 + px(24)), Y0 + 0.3 + row * 2.1
    d.card(s, x, y, cw3, 1.8, f"pt-{i}", H["orange"] if row else H["navy2"])
    d.oval(s, x + 0.25, y + 0.3, 0.42, 0.42, fill=H["navy2"], line=H["navy2"])
    d.txt(s, str(i + 1), x=x + 0.25, y=y + 0.3, w=0.42, h=0.42, size=13, bold=True, color=H["white"], align="center", valign="middle")
    d.txt(s, t, x=x + 0.8, y=y + 0.28, w=cw3 - 1.0, h=0.48, size=pt(20), bold=True, color=H["navy2"], valign="middle")
    d.txt(s, body, x=x + 0.25, y=y + 1.0, w=cw3 - 0.5, h=0.6, size=pt(19))

# ---------- Plan
s = d.content("Plan and cost", "Plan: what each phase delivers and achieves")
for i, (t, when, top, outs, wins) in enumerate(C["outcomes"]):
    x = X0 + i * (cw3 + px(24))
    d.card(s, x, Y0, cw3, 5.3, f"ph-{i}", top)
    d.txt(s, t, x=x + 0.25, y=Y0 + 0.25, w=cw3 - 0.5, h=0.42, size=pt(22), bold=True, color=H["navy2"])
    d.txt(s, when, x=x + 0.25, y=Y0 + 0.68, w=cw3 - 0.5, h=0.32, size=pt(14), color=H["muted"])
    paras = [[{"text": "Delivers", "bold": True, "color": H["navy"]}]] + ["• " + o for o in outs]
    paras += [""] + [[{"text": "Outcome for " + T["reader"], "bold": True, "color": H["orange_text"]}]] + ["• " + w for w in wins]
    d.txt(s, paras, x=x + 0.25, y=Y0 + 1.1, w=cw3 - 0.45, h=4.1, size=pt(16), space_after=5)

s = d.content("Plan and cost", T["roadmap"])
ty = d.gantt(s, weeks=10, block=2, phases=C["phases"], row_h=0.5) + 0.1
d.box(s, X0, ty, XW, 0.55, "callout", "total", d.lead("Total effort: ", C["total"]), size=pt(19), bold=True)
d.txt(s, C["total_note"], x=X0, y=ty + 0.64, w=XW, h=0.62, size=pt(14), color=H["muted"])

s = d.content("Plan and cost", T["cost"])
d.table(s, ["Item", "USD / month"], C["cost"], w=5.9, col_w=[4.0, 1.9], row_h=0.38, head_h=0.42, size=pt(16))
d.txt(s, d.lead("Reference cost: ", C["cost_note"]), x=X0, y=Y0 + 3.15, w=5.9, h=0.6, size=pt(12), color=H["muted"])
d.box(s, X0, 5.05, 5.9, 0.95, "note", "plan-note")
d.txt(s, [[{"text": "Along the roadmap", "bold": True, "color": H["navy"]}]] + C["cost_plan"],
      x=X0 + 0.25, y=5.07, w=5.5, h=0.9, size=pt(14), valign="middle")
d.box(s, X0, 6.1, 5.9, 0.55, "callout", "excl", d.lead("Excluded: ", C["cost_excl"]), size=pt(14))
d.bar_chart(s, title="Cost breakdown (USD/month)", fmt="0", **C["chart"])

s = d.content("Assumptions and risks", "Assumptions and key risks")
d.card(s, X0, Y0, cw2, 5.25, "asm", H["navy2"])
d.txt(s, "Assumptions", x=X0 + px(26), y=Y0 + 0.3, w=cw2 - 0.6, h=0.45, size=pt(26), bold=True, color=H["navy2"])
d.txt(s, d.bullets(C["assumptions"]), x=X0 + px(26), y=Y0 + 0.95, w=cw2 - 0.55, h=4.15, size=pt(17), space_after=10)
rx = X0 + cw2 + px(28)
d.card(s, rx, Y0, cw2, 5.25, "rsk", H["orange"])
d.txt(s, "Technical risks → mitigation", x=rx + px(26), y=Y0 + 0.3, w=cw2 - 0.6, h=0.45, size=pt(26), bold=True, color=H["navy2"])
for i, (r, m) in enumerate(C["risks"]):
    y = Y0 + 0.95 + i * 1.02
    d.txt(s, r, x=rx + px(26), y=y, w=cw2 - 0.55, h=0.38, size=pt(17), bold=True, color=H["navy"])
    d.txt(s, "→ " + m, x=rx + px(26), y=y + 0.4, w=cw2 - 0.55, h=0.4, size=pt(16), color=H["orange_text"])

# ---------- Appendix
s = d.content("Appendix", T["appendix"])
d.table(s, ["Finding", "Source"], C["appendix"], col_w=[5.0, XW - 5.0], row_h=0.62, head_h=0.45, size=pt(16))

d.save(OUT)
