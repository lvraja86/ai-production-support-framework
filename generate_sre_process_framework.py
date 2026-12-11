from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, Reference
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation

# ---------------------------------------------
# Style constants
# ---------------------------------------------
NAVY = "1F4E78"
LIGHT_BLUE = "D9E2F3"
PALE_BLUE = "EAF0F8"
GRAY = "595959"
WHITE = "FFFFFF"
BORDER_GRAY = "BFBFBF"

header_fill = PatternFill("solid", fgColor=NAVY)
subheader_fill = PatternFill("solid", fgColor=LIGHT_BLUE)
banner_fill = PatternFill("solid", fgColor=NAVY)
score_fill = PatternFill("solid", fgColor=PALE_BLUE)

green_fill = PatternFill("solid", fgColor="63BE7B")
lgreen_fill = PatternFill("solid", fgColor="A9D18E")
yellow_fill = PatternFill("solid", fgColor="FFEB84")
orange_fill = PatternFill("solid", fgColor="F4B084")
red_fill = PatternFill("solid", fgColor="F8696B")
lgreen_fill = PatternFill("solid", fgColor="A9D18E")

header_font = Font(color=WHITE, bold=True, size=11)
banner_font = Font(color=WHITE, bold=True, size=14)
title_font = Font(color=NAVY, bold=True, size=18)
section_font = Font(color=NAVY, bold=True, size=12)
label_font = Font(bold=True, color=GRAY)
body_font = Font(size=11)

thin_side = Side(style="thin", color=BORDER_GRAY)
box = Border(left=thin_side, right=thin_side,
             top=thin_side, bottom=thin_side)

center_wrap = Alignment(horizontal="center", vertical="center", wrap_text=True)
left_wrap = Alignment(horizontal="left", vertical="center", wrap_text=True)
top_wrap = Alignment(horizontal="left", vertical="top", wrap_text=True)

ASSESSMENT_SHEET = "SRE Process Assessment"


def style_header_row(ws, headers, row=1):
    for col_num, header in enumerate(headers, 1):
        cell = ws.cell(row, col_num, header)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = center_wrap
        cell.border = box
    ws.row_dimensions[row].height = 32


def style_subheader_row(ws, headers, row=1):
    for col_num, header in enumerate(headers, 1):
        cell = ws.cell(row, col_num, header)
        cell.fill = subheader_fill
        cell.font = Font(bold=True, color=NAVY)
        cell.alignment = center_wrap
        cell.border = box
    ws.row_dimensions[row].height = 26


def add_banner(ws, title, ncols, row=1):
    for col_num in range(1, ncols + 1):
        cell = ws.cell(row, col_num)
        cell.fill = banner_fill
        cell.font = banner_font
        cell.alignment = center_wrap
    ws.cell(row, 1).value = title
    ws.row_dimensions[row].height = 30
    ws.merge_cells(start_row=row, start_column=1,
                   end_row=row, end_column=ncols)


def finish_sheet(ws, widths, print_rows=None):
    for col_letter, width in widths.items():
        ws.column_dimensions[col_letter].width = width
    ws.sheet_view.showGridLines = False
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    if print_rows:
        ws.print_title_rows = print_rows


wb = Workbook()

# =============================================
# Sheet 1: SRE Process Assessment (60 questions)
# =============================================
# pillar -> [(assessment_area, question, weight), ...]
pillars = {
    "People & Organization": [
        ("Team Structure", "Does the team have a healthy mix of developers, administrators and operations engineers?", 5),
        ("Role Clarity", "Are SRE, developer, and operations roles and responsibilities clearly defined?", 5),
        ("Product Ownership", "Is product ownership clearly defined for every service?", 5),
        ("Team Capability", "Can the team independently develop automation scripts and tooling?", 5),
        ("Skills", "Does the team have adequate cloud, automation, and observability skills?", 5),
        ("Coverage", "Are on-call and critical operational duties covered by more than one engineer?", 5),
    ],
    "SRE Operating Model": [
        ("Shared Ownership", "Do development teams actively participate in production support?", 5),
        ("Governance", "Is the SRE operating model formally documented?", 5),
        ("Engagement Model", "Is there a defined model for how SRE engages with product teams?", 5),
        ("Escalation", "Are escalation paths between product, SRE, and infrastructure teams documented?", 5),
        ("Service Reviews", "Are regular service reviews conducted with product and SRE teams?", 5),
        ("Decision Rights", "Are decision rights for reliability versus feature delivery clearly defined?", 5),
    ],
    "Toil Management": [
        ("Toil Level", "Is operational work less than 50% of team capacity?", 5),
        ("Toil Tracking", "Is toil measured and reported regularly?", 5),
        ("Toil Budget", "Is a toil budget or reduction target defined for each team?", 5),
        ("Automation", "Are repetitive manual tasks systematically identified for automation?", 5),
        ("Manual Work", "Is manual intervention for routine operational tasks kept to a minimum?", 5),
        ("Improvement", "Are toil reduction initiatives reviewed and prioritized each quarter?", 5),
    ],
    "Incident Management": [
        ("On-Call", "Is a 24x7 on-call model established?", 5),
        ("Major Incident", "Is a formal major incident process in place?", 5),
        ("Escalation Matrix", "Is an escalation matrix maintained and tested regularly?", 5),
        ("Alert Quality", "Are alerts actionable, high-signal, and low-noise?", 5),
        ("Incident Roles", "Are incident commander and communicator roles assigned during incidents?", 5),
        ("On-Call Health", "Is on-call workload balanced and engineer wellbeing monitored?", 5),
    ],
    "Postmortem & Learning": [
        ("RCA", "Are RCAs completed for all Sev1 incidents?", 5),
        ("Blameless Culture", "Are postmortems conducted using a blameless approach?", 5),
        ("Action Items", "Are postmortem action items tracked to closure?", 5),
        ("Timeline", "Are postmortems completed within a defined timeframe after incidents?", 5),
        ("Lessons Learned", "Is there a searchable repository of incident lessons learned?", 5),
        ("Review Cadence", "Are incident trends reviewed in regular operations reviews?", 5),
    ],
    "SLI/SLO Management": [
        ("SLI Governance", "Are SLIs defined for critical services?", 5),
        ("SLO Governance", "Are SLOs approved by business stakeholders?", 5),
        ("Review Cadence", "Are SLOs reviewed and updated on a regular cadence?", 5),
        ("Coverage", "Do SLIs cover critical user journeys, not just infrastructure?", 5),
        ("Instrumentation", "Is SLI data collected automatically from production telemetry?", 5),
        ("Error Budget Link", "Are SLOs linked to error budget policies and release decisions?", 5),
    ],
    "Error Budget Management": [
        ("Error Budget", "Are error budgets defined and monitored?", 5),
        ("Policy", "Is there a documented policy for acting on error budget consumption?", 5),
        ("Burn Rate", "Are error budget burn-rate alerts configured?", 5),
        ("Release Gate", "Do release decisions consider remaining error budget?", 5),
        ("Reporting", "Is error budget consumption reported to stakeholders regularly?", 5),
        ("Exhaustion Response", "Is there a defined response when error budget is exhausted?", 5),
    ],
    "Detection & Restoration": [
        ("TTD", "Is Time To Detect tracked and within target?", 5),
        ("TTR", "Is Time To Restore tracked and within target?", 5),
        ("Availability", "Is availability measured against SLO targets?", 5),
        ("Detection Coverage", "Are detection mechanisms in place for all critical services?", 5),
        ("Restoration Automation", "Are restoration procedures automated where possible?", 5),
        ("Alert-to-Incident", "Is there an automated path from alert to incident ticket?", 5),
    ],
    "Chaos & Readiness": [
        ("Game Days", "Are service failure simulation exercises conducted?", 5),
        ("DR Exercises", "Are disaster recovery exercises performed periodically?", 5),
        ("Failure Injection", "Is chaos engineering or failure injection used for critical services?", 5),
        ("Capacity Drills", "Are capacity and load drills performed before major releases?", 5),
        ("Runbook Validation", "Are runbooks validated through exercises or real incidents?", 5),
        ("Readiness Reviews", "Are service readiness reviews conducted before major launches?", 5),
    ],
    "Operational Excellence": [
        ("Automation Coverage", "Is automation coverage measured?", 4),
        ("Continuous Improvement", "Are reliability improvements prioritized quarterly?", 4),
        ("CI/CD", "Are deployments fully automated through CI/CD pipelines?", 5),
        ("Infrastructure as Code", "Is infrastructure managed as code?", 5),
        ("Observability", "Is observability (metrics, logs, traces) implemented for critical services?", 5),
        ("Improvement Metrics", "Are operational improvement metrics tracked and trended?", 5),
    ],
}

pillar_names = list(pillars.keys())
question_count = sum(len(v) for v in pillars.values())
assert question_count == 60, f"Expected 60 questions, got {question_count}"

# Weight rationale (citable):
# 5 = Google SRE pillars (SLOs, error budgets, blameless postmortems, toil,
#     SLI governance), ISO 22301 DR objectives, ITIL major incident
# 4 = core operational capability (ITIL problem mgmt, observability,
#     automation, CI/CD)
# 3 = supporting practices; 2 = emerging/nice-to-have
weight_overrides = {
    "People & Organization": [4, 4, 4, 4, 4, 3],
    "SRE Operating Model": [5, 5, 4, 3, 4, 4],
    "Toil Management": [5, 4, 3, 4, 4, 3],
    "Incident Management": [5, 4, 4, 5, 3, 3],
    "Postmortem & Learning": [5, 5, 4, 3, 3, 3],
    "SLI/SLO Management": [5, 5, 4, 4, 4, 5],
    "Error Budget Management": [5, 5, 4, 5, 3, 4],
    "Detection & Restoration": [5, 5, 5, 4, 4, 3],
    "Chaos & Readiness": [4, 4, 3, 3, 3, 3],
    "Operational Excellence": [4, 4, 5, 4, 4, 3],
}

# =============================================
# Sheet 0: Instructions
# =============================================
ws = wb.active
ws.title = "Instructions"
ws.sheet_properties.tabColor = "7F7F7F"

add_banner(ws, "How to Complete This Assessment", 4)

ws["A3"] = "Scoring Guide"
ws["A3"].font = section_font
scoring_rows = [
    ("Weight", "Importance of the question (1-5). Prefilled; adjust if needed."),
    ("Score", "Maturity rating (0-5) based on evidence."),
    ("Weighted Score", "= Weight x Score (auto-calculated)."),
    ("RAG Status", "Green = 5 | Amber = 3-4 | Red = 0-2 (auto-calculated)."),
]
for i, (k, v) in enumerate(scoring_rows, start=4):
    ws.cell(i, 1, k).font = label_font
    ws.cell(i, 2, v).font = body_font
    ws.cell(i, 1).border = box
    ws.cell(i, 2).border = box

ws["A9"] = "Maturity Bands"
ws["A9"].font = section_font
style_subheader_row(ws, ["Score Range", "Classification"], row=10)
bands = [
    ("< 40", "Traditional Operations", red_fill, WHITE),
    ("40 - < 60", "DevOps Emerging", orange_fill, WHITE),
    ("60 - < 75", "SRE Adopting", yellow_fill, NAVY),
    ("75 - < 90", "Mature SRE", lgreen_fill, NAVY),
    (">= 90", "Elite SRE Organization", green_fill, NAVY),
]
for i, (rng, label, fill, fcolor) in enumerate(bands, start=11):
    for col_num, val in enumerate((rng, label), 1):
        c = ws.cell(i, col_num, val)
        c.fill = fill
        c.font = Font(bold=True, color=fcolor)
        c.border = box
        c.alignment = center_wrap

ws["A17"] = "Assessment Metadata"
ws["A17"].font = section_font
metadata = [
    ("Application / Service Name", ""),
    ("Environment / Scope", ""),
    ("Assessor", ""),
    ("Assessment Date", "=TODAY()"),
]
for i, (label, value) in enumerate(metadata, start=18):
    lc = ws.cell(i, 1, label)
    lc.font = label_font
    lc.border = box
    vc = ws.cell(i, 2, value)
    vc.font = body_font
    vc.border = box
    if label == "Assessment Date":
        vc.number_format = "yyyy-mm-dd"

ws["A23"] = ("Weighting rationale: 5 = Google SRE pillars (SLI/SLO "
             "governance, error budgets, blameless postmortems, toil) / "
             "ISO 22301 DR objectives / ITIL major incident; "
             "4 = core operational capability; 3 = supporting practices.")
ws["A23"].font = Font(italic=True, color=GRAY, size=10)
ws["A23"].alignment = left_wrap
ws.merge_cells("A23:D23")
ws.row_dimensions[23].height = 40

ws["A24"] = ("Notes: Score of 5 (Green) requires documented evidence in the "
             "Evidence column. Pillar scores on the Dashboard are "
             "weight-normalized percentages.")
ws["A24"].font = Font(italic=True, color=GRAY)
ws.merge_cells("A24:D24")
ws.row_dimensions[24].height = 30

ws["A26"] = "References"
ws["A26"].font = section_font

references = [
    "Google SRE Book - Beyer, Jones, Petoff, Murphy (O'Reilly, 2016): "
    "SLIs/SLOs, error budgets, blameless postmortems, toil reduction, "
    "service level management",
    "Accelerate - Forsgren, Humble, Kim (IT Revolution, 2018): "
    "technical practices and delivery performance",
    "NIST Cybersecurity Framework v2.0 (2024) & ISO/IEC 27001:2022: "
    "security controls and governance",
    "ISO 22301:2019 / Business Continuity Institute: "
    "RTO, RPO, disaster recovery exercises",
    "ITIL 4: incident, problem, and major incident management; "
    "on-call and escalation practices",
]
for i, ref in enumerate(references, start=27):
    cell = ws.cell(i, 1, ref)
    cell.font = Font(size=10, color=GRAY)
    cell.alignment = left_wrap
    ws.merge_cells(start_row=i, start_column=1,
                   end_row=i, end_column=4)
    ws.row_dimensions[i].height = 28

finish_sheet(ws, {"A": 30, "B": 60, "C": 14, "D": 14})

# =============================================
# Sheet 1: SRE Process Assessment (60 questions)
# =============================================
ws = wb.create_sheet(ASSESSMENT_SHEET)
ws.sheet_properties.tabColor = NAVY

add_banner(ws, "SRE Process Assessment", 10)

assess_headers = [
    "Sl#", "Pillar", "Assessment Area", "Question",
    "Weight", "Score (0-5)", "Weighted Score",
    "RAG Status", "Evidence", "Comments"
]
style_header_row(ws, assess_headers, row=2)

weight_dv = DataValidation(type="whole", operator="between",
                           formula1="1", formula2="5")
weight_dv.add("E2:E500")
score_dv = DataValidation(type="whole", operator="between",
                          formula1="0", formula2="5")
score_dv.add("F2:F500")
ws.add_data_validation(weight_dv)
ws.add_data_validation(score_dv)

row = 3
sl = 1
for pillar, items in pillars.items():
    for idx, (area, question, _weight) in enumerate(items):
        weight = weight_overrides[pillar][idx]
        ws.cell(row, 1).value = sl
        ws.cell(row, 2).value = pillar
        ws.cell(row, 3).value = area

        q = ws.cell(row, 4, question)
        q.font = body_font
        q.alignment = top_wrap
        q.border = box

        ws.cell(row, 5).value = weight
        ws.cell(row, 6).value = None
        ws.cell(row, 7).value = f"=E{row}*F{row}"
        ws.cell(row, 7).number_format = "0"
        ws.cell(row, 8).value = (
            f'=IF(F{row}="","",IF(F{row}=5,"Green",'
            f'IF(F{row}>=3,"Amber","Red")))'
        )

        for col_num in (1, 2, 3, 5, 6, 7, 8):
            c = ws.cell(row, col_num)
            c.font = body_font
            c.border = box
            c.alignment = center_wrap if col_num != 3 else left_wrap

        for col_num in (9, 10):
            c = ws.cell(row, col_num)
            c.font = body_font
            c.alignment = top_wrap
            c.border = box

        ws.row_dimensions[row].height = 30
        row += 1
        sl += 1

last_q_row = row - 1          # 62
overall_row = last_q_row + 2  # 64
maturity_row = overall_row + 1

for col_num in range(1, 11):
    cell = ws.cell(overall_row, col_num)
    cell.fill = score_fill
    cell.font = Font(bold=True, color=NAVY)
    cell.border = box
ws.cell(overall_row, 4).value = "Overall Score %"
ws.cell(overall_row, 4).alignment = center_wrap
ov = ws.cell(overall_row, 7)
ov.value = (
    f"=SUM(G3:G{last_q_row})/(SUM(E3:E{last_q_row})*5)*100"
)
ov.number_format = "0.0"
ov.alignment = center_wrap
ov.font = Font(bold=True, color=NAVY)

for col_num in range(1, 11):
    cell = ws.cell(maturity_row, col_num)
    cell.fill = subheader_fill
    cell.font = Font(bold=True, color=NAVY)
    cell.border = box
ws.cell(maturity_row, 4).value = "Maturity"
ws.cell(maturity_row, 4).alignment = center_wrap
mat = ws.cell(maturity_row, 7)
mat.value = (
    f'=IF(G{overall_row}<40,"Traditional Operations",'
    f'IF(G{overall_row}<60,"DevOps Emerging",'
    f'IF(G{overall_row}<75,"SRE Adopting",'
    f'IF(G{overall_row}<90,"Mature SRE",'
    f'"Elite SRE Organization"))))'
)
mat.alignment = center_wrap
mat.font = Font(bold=True, color=NAVY)

# RAG text coloring on status column
for txt, fill in (("Green", green_fill), ("Amber", yellow_fill), ("Red", red_fill)):
    ws.conditional_formatting.add(
        f"H3:H{last_q_row}",
        FormulaRule(formula=[f'H3="{txt}"'], fill=fill)
    )

finish_sheet(
    ws,
    {"A": 6, "B": 24, "C": 22, "D": 58, "E": 9,
     "F": 11, "G": 12, "H": 11, "I": 26, "J": 26},
    print_rows="1:2"
)
ws.freeze_panes = "A3"

# =============================================
# Sheet 2: SLI/SLO Scorecard
# =============================================
scorecard = wb.create_sheet("SLI-SLO Scorecard")
scorecard.sheet_properties.tabColor = "2E75B6"

add_banner(scorecard, "SLI/SLO Scorecard", 7)

sc_headers = [
    "Metric", "Focus Area", "Target", "Actual",
    "Status", "Owner", "Comments"
]
style_header_row(scorecard, sc_headers, row=2)

customer_metrics = [
    ("Time To Detect", "Customer", "< 5 min"),
    ("Time To Restore", "Customer", "< 30 min"),
    ("Time To RCA", "Customer", "< 5 days"),
    ("Availability", "Customer", ">= 99.9%"),
    ("Error Budget", "Customer", "> 0 remaining"),
    ("Latency", "Customer", "p99 < 500 ms"),
]
operational_metrics = [
    ("Operational Workload", "Operational", "< 50% capacity"),
    ("RCA Compliance", "Operational", "100% of Sev1/Sev2"),
    ("Product Team Participation", "Operational", "> 80% participation"),
    ("Automation Coverage", "Operational", "> 70% of ops tasks"),
    ("Repeat Incident Rate", "Operational", "< 10% of incidents"),
]

status_dv = DataValidation(type="list",
                           formula1='"Green,Amber,Red"')
status_dv.add("E2:E500")
scorecard.add_data_validation(status_dv)

row = 3
for metric, focus, target in customer_metrics:
    vals = [metric, focus, target, None, None, None, None]
    for col_num, val in enumerate(vals, 1):
        cell = scorecard.cell(row, col_num, val)
        cell.font = body_font
        cell.border = box
        cell.alignment = (left_wrap if col_num in (1, 7)
                          else center_wrap)
    scorecard.row_dimensions[row].height = 26
    row += 1

for col_num in range(1, 8):
    cell = scorecard.cell(row, col_num)
    cell.fill = subheader_fill
    cell.font = Font(bold=True, color=NAVY)
    cell.border = box
scorecard.cell(row, 1).value = "Operational-Focused Metrics"
scorecard.cell(row, 1).alignment = left_wrap
scorecard.merge_cells(start_row=row, start_column=1,
                      end_row=row, end_column=7)
scorecard.row_dimensions[row].height = 24
row += 1

for metric, focus, target in operational_metrics:
    vals = [metric, focus, target, None, None, None, None]
    for col_num, val in enumerate(vals, 1):
        cell = scorecard.cell(row, col_num, val)
        cell.font = body_font
        cell.border = box
        cell.alignment = (left_wrap if col_num in (1, 7)
                          else center_wrap)
    scorecard.row_dimensions[row].height = 26
    row += 1

last_sc_row = row - 1

for txt, fill in (("Green", green_fill), ("Amber", yellow_fill), ("Red", red_fill)):
    scorecard.conditional_formatting.add(
        f"E3:E{last_sc_row}",
        FormulaRule(formula=[f'E3="{txt}"'], fill=fill)
    )

finish_sheet(
    scorecard,
    {"A": 26, "B": 14, "C": 20, "D": 16, "E": 10,
     "F": 14, "G": 34, "H": 20},
    print_rows="1:2"
)
scorecard.freeze_panes = "A3"

# =============================================
# Sheet 3: Dashboard
# =============================================
dashboard = wb.create_sheet("Dashboard")
dashboard.sheet_properties.tabColor = "548235"

add_banner(dashboard, "SRE Process Maturity Dashboard", 5)

style_header_row(dashboard, ["Pillar", "Score %", "Status"], row=2)

S = f"'{ASSESSMENT_SHEET}'"
for i, pillar in enumerate(pillar_names):
    r = 3 + i
    dashboard.cell(r, 1).value = pillar
    dashboard.cell(r, 1).font = body_font
    dashboard.cell(r, 1).alignment = left_wrap
    dashboard.cell(r, 1).border = box

    sc = dashboard.cell(r, 2)
    sc.value = (
        f"=SUMIF({S}!$C$3:$C${last_q_row},A{r},{S}!$G$3:$G${last_q_row})/"
        f"(SUMIF({S}!$C$3:$C${last_q_row},A{r},{S}!$E$3:$E${last_q_row})*5)*100"
    )
    sc.number_format = "0.0"
    sc.font = body_font
    sc.alignment = center_wrap
    sc.border = box

    st = dashboard.cell(r, 3)
    st.value = (
        f'=IF(B{r}>=75,"Green",IF(B{r}>=60,"Amber","Red"))'
    )
    st.font = body_font
    st.alignment = center_wrap
    st.border = box

last_dom_row = 2 + len(pillar_names)   # 12

# Overall + maturity
dashboard.cell(14, 1).value = "Overall Maturity Score"
dashboard.cell(14, 2).value = f"={S}!G{overall_row}"
dashboard.cell(14, 2).number_format = "0.0"
dashboard.cell(15, 1).value = "Maturity Classification"
dashboard.cell(15, 2).value = (
    f'=IF(B14<40,"Traditional Operations",'
    f'IF(B14<60,"DevOps Emerging",'
    f'IF(B14<75,"SRE Adopting",'
    f'IF(B14<90,"Mature SRE","Elite SRE Organization"))))'
)
for r in (14, 15):
    for col in (1, 2):
        c = dashboard.cell(r, col)
        c.fill = subheader_fill
        c.font = Font(bold=True, color=NAVY)
        c.border = box
        c.alignment = center_wrap

# RAG summary block (question-level)
rags = [("Green", "63BE7B", WHITE), ("Amber", "FFEB84", NAVY), ("Red", "F8696B", WHITE)]
dashboard.cell(2, 4, "RAG Summary").font = Font(bold=True, color=NAVY)
for i, (label, color, fcolor) in enumerate(rags):
    rr = 3 + i
    dashboard.cell(rr, 4, label).font = body_font
    dashboard.cell(rr, 4).border = box
    dashboard.cell(rr, 4).alignment = center_wrap
    cnt = dashboard.cell(
        rr, 5,
        f'=COUNTIF({S}!$H$3:$H${last_q_row},"{label}")'
    )
    cnt.font = body_font
    cnt.border = box
    cnt.alignment = center_wrap
    cnt.fill = PatternFill("solid", fgColor=color)
    cnt.font = Font(bold=True, color=fcolor)

# Pillar score RAG (5-band maturity colors)
ps_range = f"B3:B{last_dom_row}"
for op, formulas, fill in [
    ("greaterThanOrEqual", ["90"], green_fill),
    ("between", ["75", "89.99"], lgreen_fill),
    ("between", ["60", "74.99"], yellow_fill),
    ("between", ["40", "59.99"], orange_fill),
    ("lessThan", ["40"], red_fill),
]:
    dashboard.conditional_formatting.add(
        ps_range,
        CellIsRule(operator=op, formula=formulas, fill=fill)
    )

status_range = f"C3:C{last_dom_row}"
for txt, fill in (("Green", green_fill), ("Amber", yellow_fill), ("Red", red_fill)):
    dashboard.conditional_formatting.add(
        status_range,
        FormulaRule(formula=[f'C3="{txt}"'], fill=fill)
    )

# Chart
chart = BarChart()
chart.title = "Pillar Maturity Scores"
chart.width = 16
chart.height = 9

data = Reference(dashboard, min_col=2, min_row=2, max_row=last_dom_row)
cats = Reference(dashboard, min_col=1, min_row=3, max_row=last_dom_row)
chart.add_data(data, titles_from_data=True)
chart.set_categories(cats)
dashboard.add_chart(chart, "G2")

finish_sheet(
    dashboard,
    {"A": 28, "B": 12, "C": 10, "D": 12, "E": 8,
     "F": 3, "G": 3, "H": 3},
    print_rows="1:2"
)
dashboard.freeze_panes = "A3"

# =============================================
# Sheet 4: Executive Summary
# =============================================
summary = wb.create_sheet("Executive Summary")
summary.sheet_properties.tabColor = "BF8F00"

add_banner(summary, "Executive Summary", 4)

summary["A3"] = "Assessment Results"
summary["A3"].font = section_font
style_subheader_row(summary, ["Metric", "Value"], row=4)

metrics = [
    ("Overall Score %", f"=Dashboard!B14", "0.0"),
    ("Maturity Rating", "=Dashboard!B15", None),
    ("Questions Assessed", f"=COUNTA('{ASSESSMENT_SHEET}'!$F$3:$F${last_q_row})", "0"),
    ("Completion %", f"=COUNTA('{ASSESSMENT_SHEET}'!$F$3:$F${last_q_row})/60", "0%"),
    ("Green Responses", f"=COUNTIF('{ASSESSMENT_SHEET}'!$H$3:$H${last_q_row},\"Green\")", "0"),
    ("Amber Responses", f"=COUNTIF('{ASSESSMENT_SHEET}'!$H$3:$H${last_q_row},\"Amber\")", "0"),
    ("Red Responses", f"=COUNTIF('{ASSESSMENT_SHEET}'!$H$3:$H${last_q_row},\"Red\")", "0"),
    ("Assessment Date", "=TODAY()", "yyyy-mm-dd"),
]

for i, (label, formula, fmt) in enumerate(metrics, start=5):
    c1 = summary.cell(i, 1, label)
    c1.font = label_font
    c1.border = box
    c1.alignment = left_wrap
    c2 = summary.cell(i, 2, formula)
    c2.font = body_font
    c2.border = box
    c2.alignment = center_wrap
    if fmt:
        c2.number_format = fmt
    summary.row_dimensions[i].height = 24

summary["A13"] = "Strengths (Top Pillars)"
summary["A13"].font = section_font
style_subheader_row(summary, ["Rank", "Pillar", "Score %"], row=14)

for i in range(1, 4):
    r = 14 + i
    summary.cell(r, 1).value = i
    name_c = summary.cell(
        r, 2,
        f"=INDEX(Dashboard!$A$3:$A${last_dom_row},"
        f"MATCH(LARGE(Dashboard!$B$3:$B${last_dom_row},{i}),"
        f"Dashboard!$B$3:$B${last_dom_row},0))"
    )
    score_c = summary.cell(
        r, 3,
        f"=LARGE(Dashboard!$B$3:$B${last_dom_row},{i})"
    )
    score_c.number_format = "0.0"
    for col in (1, 2, 3):
        c = summary.cell(r, col)
        c.font = body_font
        c.border = box
        c.alignment = center_wrap
    summary.row_dimensions[r].height = 24

summary["A19"] = "Improvement Areas (Bottom Pillars)"
summary["A19"].font = section_font
style_subheader_row(summary, ["Rank", "Pillar", "Score %"], row=20)

for i in range(1, 4):
    r = 20 + i
    summary.cell(r, 1).value = i
    name_c = summary.cell(
        r, 2,
        f"=INDEX(Dashboard!$A$3:$A${last_dom_row},"
        f"MATCH(SMALL(Dashboard!$B$3:$B${last_dom_row},{i}),"
        f"Dashboard!$B$3:$B${last_dom_row},0))"
    )
    score_c = summary.cell(
        r, 3,
        f"=SMALL(Dashboard!$B$3:$B${last_dom_row},{i})"
    )
    score_c.number_format = "0.0"
    for col in (1, 2, 3):
        c = summary.cell(r, col)
        c.font = body_font
        c.border = box
        c.alignment = center_wrap
    summary.row_dimensions[r].height = 24

summary["A25"] = "Recommendations"
summary["A25"].font = section_font
summary["A27"] = (
    "Prioritize improvement areas below 75% to reach Mature SRE. "
    "Address Red-rated questions first, then Amber. "
    "Track remediation actions in Risk_Register and review progress "
    "in monthly service reviews. Target: Elite SRE Organization (90%+)."
)
summary["A27"].font = body_font
summary["A27"].alignment = left_wrap
summary.merge_cells("A27:D27")
summary.row_dimensions[27].height = 45

finish_sheet(
    summary,
    {"A": 26, "B": 34, "C": 12, "D": 14},
    print_rows="1:2"
)

# =============================================
# Sheet 5: Risk Register
# =============================================
risk = wb.create_sheet("Risk Register")
risk.sheet_properties.tabColor = "C00000"

add_banner(risk, "Risk Register", 6)
style_header_row(
    risk,
    ["Linked Pillar", "Risk", "Severity", "Recommendation", "Owner", "Status"],
    row=2
)

risk_rows = [
    ("People & Organization", "Key-person dependency on critical operational duties", "High",
     "Cross-train engineers and document critical procedures", "", "Open"),
    ("SRE Operating Model", "SRE engagement model undefined causing unclear accountability", "High",
     "Document the SRE operating model and engagement charter", "", "Open"),
    ("Toil Management", "Operational toil exceeds 50% of team capacity", "Medium",
     "Track toil weekly and assign automation owners", "", "Open"),
    ("Incident Management", "No formal major incident process", "High",
     "Define major incident roles, bridge, and communication plan", "", "Open"),
    ("Postmortem & Learning", "RCAs not completed for all major incidents", "Medium",
     "Mandate RCAs for Sev1/Sev2 with tracked action items", "", "Open"),
    ("SLI/SLO Management", "SLIs/SLOs undefined for tier-1 services", "High",
     "Define SLIs for critical journeys and approve SLOs with stakeholders", "", "Open"),
    ("Error Budget Management", "No error budget policy driving release decisions", "Medium",
     "Implement error budget tracking and release gating policy", "", "Open"),
    ("Detection & Restoration", "TTD/TTR targets not tracked or missed", "High",
     "Instrument TTD/TTR metrics and set per-service targets", "", "Open"),
    ("Chaos & Readiness", "No game days or failure simulation exercises", "Medium",
     "Schedule quarterly game days for critical services", "", "Open"),
    ("Operational Excellence", "Low automation coverage across operations", "Medium",
     "Prioritize automation backlog and set coverage targets", "", "Open"),
]

for i, values in enumerate(risk_rows):
    r = 3 + i
    for col_num, val in enumerate(values, 1):
        cell = risk.cell(r, col_num, val)
        cell.font = body_font
        cell.border = box
        cell.alignment = left_wrap if col_num in (2, 4, 5) else center_wrap
    risk.row_dimensions[r].height = 30

last_risk_row = 2 + len(risk_rows)

sev_dv = DataValidation(type="list", formula1='"High,Medium,Low"')
sev_dv.add(f"C3:C{last_risk_row + 50}")
risk.add_data_validation(sev_dv)

stat_dv = DataValidation(type="list",
                         formula1='"Open,In Progress,Closed"')
stat_dv.add(f"F3:F{last_risk_row + 50}")
risk.add_data_validation(stat_dv)

for txt, fill, fcolor in (
    ("High", red_fill, WHITE),
    ("Medium", orange_fill, WHITE),
    ("Low", green_fill, NAVY),
):
    risk.conditional_formatting.add(
        f"C3:C{last_risk_row + 50}",
        FormulaRule(formula=[f'C3="{txt}"'], fill=fill)
    )

finish_sheet(
    risk,
    {"A": 24, "B": 45, "C": 11, "D": 50, "E": 14, "F": 11},
    print_rows="1:2"
)
risk.freeze_panes = "A3"

# =============================================
# Sheet 6: Guiding Principles
# =============================================
principles = wb.create_sheet("Guiding Principles")
principles.sheet_properties.tabColor = "7030A0"

add_banner(principles, "Guiding Principles & Maturity Model", 4)

principles["A3"] = "SRE Guiding Principles"
principles["A3"].font = section_font
style_subheader_row(
    principles,
    ["Principle", "Principle Statement", "Practical Application"],
    row=4
)

principle_rows = [
    ("Shared Ownership",
     "Reliability is a shared responsibility between product engineering and SRE.",
     "Developers participate in on-call, incidents, and reliability reviews for their services."),
    ("Toil Reduction",
     "Repetitive manual operational work must be systematically automated.",
     "Track toil, cap it below 50% of capacity, and prioritize the automation backlog."),
    ("Blameless Culture",
     "Incidents are learning opportunities, not blame events.",
     "Run blameless postmortems with tracked action items for every major incident."),
    ("SLI/SLO Governance",
     "Service levels are defined, measured, and agreed with stakeholders.",
     "Maintain SLIs for critical journeys and review SLOs monthly with product owners."),
    ("Error Budgets",
     "Reliability targets drive release and risk decisions.",
     "Freeze risky releases when error budget is exhausted; fund reliability work to restore it."),
    ("Game Days",
     "Resilience is proven through controlled failure, not assumed.",
     "Run scheduled game days and chaos experiments for critical services."),
    ("Detection and Restoration Goals",
     "Fast detection and recovery are explicit, measured objectives.",
     "Define TTD/TTR targets per service and report them in regular service reviews."),
]

for i, (name, statement, application) in enumerate(principle_rows):
    r = 5 + i
    for col_num, val in enumerate((name, statement, application), 1):
        cell = principles.cell(r, col_num, val)
        cell.font = body_font
        cell.border = box
        cell.alignment = left_wrap if col_num > 1 else center_wrap
    principles.row_dimensions[r].height = 42

principles["A13"] = "Maturity Model"
principles["A13"].font = section_font
style_subheader_row(
    principles,
    ["Maturity Level", "Score Range", "Description"],
    row=14
)

maturity_rows = [
    ("Traditional Operations", "< 40",
     "Reactive support model; manual processes; limited measurement; reliability is best-effort."),
    ("DevOps Emerging", "40 - < 60",
     "CI/CD adopted; basic monitoring in place; on-call exists; SLOs not yet formalized."),
    ("SRE Adopting", "60 - < 75",
     "SLIs/SLOs introduced; blameless postmortems; error budgets emerging; automation growing."),
    ("Mature SRE", "75 - < 90",
     "Error budget governance; regular game days; strong automation; SRE embedded with product teams."),
    ("Elite SRE Organization", ">= 90",
     "SRE operates as an engineering discipline; predictive reliability; advanced automation and AIOps; industry-leading practices."),
]

for i, (level, rng, desc) in enumerate(maturity_rows):
    r = 15 + i
    for col_num, val in enumerate((level, rng, desc), 1):
        cell = principles.cell(r, col_num, val)
        cell.font = body_font
        cell.border = box
        cell.alignment = left_wrap if col_num == 3 else center_wrap
    principles.row_dimensions[r].height = 40

finish_sheet(
    principles,
    {"A": 26, "B": 45, "C": 60, "D": 14},
    print_rows="1:2"
)

# =============================================
# Save Workbook
# =============================================
wb.properties.title = "SRE Process Assessment Framework"
wb.properties.creator = "Enterprise SRE Assessment Framework"

wb.save("SRE_Process_Assessment_Framework.xlsx")
print("Workbook created successfully.")
