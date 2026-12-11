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

header_font = Font(color=WHITE, bold=True, size=11)
banner_font = Font(color=WHITE, bold=True, size=14)
title_font = Font(color=NAVY, bold=True, size=18)
section_font = Font(color=NAVY, bold=True, size=12)
label_font = Font(bold=True, color=GRAY)
body_font = Font(size=11)

green_fill = PatternFill("solid", fgColor="63BE7B")
yellow_fill = PatternFill("solid", fgColor="FFEB84")
orange_fill = PatternFill("solid", fgColor="F4B084")
red_fill = PatternFill("solid", fgColor="F8696B")
lgreen_fill = PatternFill("solid", fgColor="A9D18E")

thin_side = Side(style="thin", color=BORDER_GRAY)
box = Border(left=thin_side, right=thin_side,
             top=thin_side, bottom=thin_side)

center_wrap = Alignment(horizontal="center", vertical="center", wrap_text=True)
left_wrap = Alignment(horizontal="left", vertical="center", wrap_text=True)
top_wrap = Alignment(horizontal="left", vertical="top", wrap_text=True)


def style_header_row(ws, headers, row=1, ncols=None):
    ncols = ncols or len(headers)
    for col_num in range(1, ncols + 1):
        cell = ws.cell(row, col_num)
        cell.value = headers[col_num - 1]
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = center_wrap
        cell.border = box
    ws.row_dimensions[row].height = 32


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

# ---------------------------------------------
# Instructions Sheet
# ---------------------------------------------
ws = wb.active
ws.title = "Instructions"
ws.sheet_properties.tabColor = "7F7F7F"

add_banner(ws, "Enterprise SRE Assessment Framework", 4)
ws["A2"] = "Weight × Value scoring model  •  13 domains  •  V4 question bank"
ws["A2"].font = Font(italic=True, color=GRAY, size=11)

ws["A4"] = "How Scoring Works"
ws["A4"].font = section_font

scoring = [
    ("Weight", "Importance of the question (1-5)"),
    ("Value", "Maturity rating (0-5)"),
    ("Score", "= Weight × Value"),
    ("Domain Score %", "= ΣScore / (ΣWeight × 5) × 100")
]
for i, (k, v) in enumerate(scoring, start=5):
    ws.cell(i, 1).value = k
    ws.cell(i, 1).font = label_font
    ws.cell(i, 2).value = v
    ws.cell(i, 2).font = body_font

ws["A10"] = "Maturity Bands"
ws["A10"].font = section_font

band_headers = ["Score Range", "Classification"]
for col_num, h in enumerate(band_headers, 1):
    cell = ws.cell(11, col_num)
    cell.value = h
    cell.fill = subheader_fill
    cell.font = Font(bold=True, color=NAVY)
    cell.border = box
    cell.alignment = center_wrap

bands = [
    ("< 50", "Initial", red_fill, WHITE),
    ("50 - < 70", "Managed", orange_fill, WHITE),
    ("70 - < 85", "Reliable", yellow_fill, NAVY),
    ("85 - 100", "Elite", green_fill, NAVY),
]
for i, (rng, label, fill, font_color) in enumerate(bands, start=12):
    c1 = ws.cell(i, 1, rng)
    c2 = ws.cell(i, 2, label)
    for c in (c1, c2):
        c.fill = fill
        c.font = Font(bold=True, color=font_color)
        c.border = box
        c.alignment = center_wrap

ws["A17"] = ("Complete every domain sheet, then review "
             "Executive_Dashboard and Executive_Summary.")
ws["A17"].font = Font(italic=True, color=GRAY)

ws["A19"] = "Assessment Metadata"
ws["A19"].font = section_font

metadata = [
    ("Application / Service Name", ""),
    ("Environment / Scope", ""),
    ("Assessor", ""),
    ("Assessment Date", "=TODAY()"),
]
for i, (label, value) in enumerate(metadata, start=20):
    lc = ws.cell(i, 1, label)
    lc.font = label_font
    lc.border = box
    vc = ws.cell(i, 2, value)
    vc.font = body_font
    vc.border = box
    if label == "Assessment Date":
        vc.number_format = "yyyy-mm-dd"

ws["A25"] = ("Weighting rationale: 5 = DORA four keys / Google SRE pillars "
             "(SLOs, error budgets, blameless postmortems) / NIST CSF & "
             "ISO 27001 security controls / ISO 22301 DR objectives; "
             "4 = core operational capability (ITIL, observability, "
             "automation); 3 = supporting documentation; 2 = emerging.")
ws["A25"].font = Font(italic=True, color=GRAY, size=10)
ws["A25"].alignment = left_wrap
ws.merge_cells("A25:D25")
ws.row_dimensions[25].height = 45

ws["A26"] = ("Note: Criticality (High/Medium/Low) is captured for triage; "
             "scores are calculated as Weight x Value. Record supporting "
             "evidence in the Evidence/Comments column for audit.")
ws["A26"].font = Font(italic=True, color=GRAY)
ws["A26"].alignment = left_wrap
ws.merge_cells("A26:D26")
ws.row_dimensions[26].height = 30

ws["A28"] = "References"
ws["A28"].font = section_font

references = [
    "Google SRE Book - Beyer, Jones, Petoff, Murphy (O'Reilly, 2016): "
    "SLIs/SLOs, error budgets, blameless postmortems, toil reduction",
    "Accelerate - Forsgren, Humble, Kim (IT Revolution, 2018) / DORA: "
    "deployment frequency, lead time for change, change failure rate, MTTR",
    "NIST Cybersecurity Framework v2.0 (2024) & ISO/IEC 27001:2022: "
    "security controls, segregation of duties, secrets management, "
    "vulnerability remediation",
    "ISO 22301:2019 / Business Continuity Institute: RTO, RPO, "
    "disaster recovery testing",
    "ITIL 4: incident, problem, and major incident management practices",
]
for i, ref in enumerate(references, start=29):
    cell = ws.cell(i, 1, ref)
    cell.font = Font(size=10, color=GRAY)
    cell.alignment = left_wrap
    ws.merge_cells(start_row=i, start_column=1,
                   end_row=i, end_column=4)
    ws.row_dimensions[i].height = 28

finish_sheet(ws, {"A": 26, "B": 34, "C": 12, "D": 12})

# ---------------------------------------------
# Question Bank
# ---------------------------------------------
domains = {
    "Supportability": [
        "Are application logs detailed enough to troubleshoot incidents?",
        "Are logs centrally collected and searchable?",
        "Are log retention policies defined and enforced?",
        "Do logs include correlation IDs for tracing transactions?",
        "Are runbooks available for common operational issues?",
        "Can failed transactions be replayed safely?",
        "Is support documentation current and accessible?",
        "Are critical alerts routed to support teams automatically?"
    ],
    "Reliability": [
        "Are SLIs defined for critical user journeys?",
        "Are SLOs approved by business stakeholders?",
        "Is error budget consumption tracked regularly?",
        "Are reliability reviews performed monthly?",
        "Is MTTR measured and reported?",
        "Is MTTD measured and reported?",
        "Are repeat incidents analyzed and eliminated?",
        "Are dependency failures tested periodically?"
    ],
    "Observability": [
        "Are Golden Signals monitored for all critical services?",
        "Is distributed tracing implemented end-to-end?",
        "Is OpenTelemetry or equivalent standard adopted?",
        "Are application metrics retained for trend analysis?",
        "Is Real User Monitoring enabled?",
        "Is Synthetic Monitoring configured for critical journeys?",
        "Can teams correlate metrics logs and traces?",
        "Is service dependency mapping available?"
    ],
    "Availability_DR": [
        "Is application deployed in a highly available configuration?",
        "Are web servers redundant across nodes?",
        "Are application servers redundant across nodes?",
        "Is database failover automated?",
        "Are RTO targets formally defined?",
        "Are RPO targets formally defined?",
        "Is disaster recovery tested at least annually?",
        "Are backup restores validated regularly?"
    ],
    "Scalability": [
        "Is baseline TPS capacity documented?",
        "Is peak TPS capacity known and tested?",
        "Are load tests performed before major releases?",
        "Are stress tests performed to identify breakpoints?",
        "Does application support horizontal scaling?",
        "Are autoscaling policies configured?",
        "Are performance bottlenecks tracked and remediated?",
        "Is capacity forecasting performed periodically?"
    ],
    "Incident_Management": [
        "Is there a documented on-call support model?",
        "Are alerts actionable and low-noise?",
        "Is automated ticket creation enabled?",
        "Is escalation matrix reviewed regularly?",
        "Are RCAs completed for critical incidents?",
        "Are blameless postmortems conducted?",
        "Are problem records tracked to closure?",
        "Is incident communication standardized?"
    ],
    "DORA_Metrics": [
        "Is deployment frequency measured?",
        "Is lead time for change measured?",
        "Is change failure rate tracked?",
        "Is mean time to restore service measured?",
        "Are DORA metrics reviewed with engineering teams?"
    ],
    "Automation": [
        "Is CI/CD pipeline used for deployments?",
        "Is deployment rollback automated?",
        "Are operational runbooks automated where possible?",
        "Is self-healing implemented for common failures?",
        "Is infrastructure managed as code?",
        "Are configuration changes version controlled?"
    ],
    "Platform_Engineering": [
        "Are workloads containerized?",
        "Is Kubernetes used with operational standards?",
        "Is GitOps adopted for deployments?",
        "Is service catalog available for teams?",
        "Are platform standards documented and enforced?"
    ],
    "Security_DevSecOps": [
        "Are SAST scans integrated into CI/CD?",
        "Are DAST scans performed regularly?",
        "Are secrets stored in secure vaults?",
        "Are vulnerabilities tracked to remediation?",
        "Is segregation of duties enforced?",
        "Are privileged accesses reviewed periodically?"
    ],
    "Middleware_Data": [
        "Are MQ/Kafka components monitored end-to-end?",
        "Are message queues protected from build-up?",
        "Is schema evolution governed and documented?",
        "Are database replication health checks automated?",
        "Are data retention and archival policies implemented?"
    ],
    "AIOps": [
        "Is event correlation used to reduce alert noise?",
        "Are anomaly detection capabilities implemented?",
        "Are predictive alerts generated for capacity issues?",
        "Is automated remediation used for known issues?",
        "Is operational data used for AI-driven insights?"
    ],
    "SRE_Process": [
        "Is SRE operating model defined?",
        "Are SLO reviews conducted monthly?",
        "Are error budget reviews conducted?",
        "Is toil measured?",
        "Are reliability improvements prioritized?"
    ]
}

domain_names = list(domains.keys())
score_rows = {}
q_last_rows = {}

# Weight rationale (citable):
# 5 = DORA four keys (deploy freq, lead time, CFR, MTTR), Google SRE pillars
#     (SLOs, error budgets, blameless postmortems, toil), NIST CSF/ISO 27001
#     security controls, ISO 22301 DR (RTO/RPO/DR test)
# 4 = core operational capability (ITIL incident/problem, observability,
#     automation, HA)
# 3 = supporting/documentation; 2 = emerging/nice-to-have (AIOps, catalogs)
domain_weights = {
    "Supportability": [4, 4, 3, 4, 4, 3, 3, 3],
    "Reliability": [5, 5, 5, 4, 5, 4, 4, 3],
    "Observability": [5, 4, 4, 3, 3, 3, 4, 3],
    "Availability_DR": [5, 4, 4, 5, 5, 5, 4, 4],
    "Scalability": [3, 4, 4, 3, 4, 4, 3, 3],
    "Incident_Management": [5, 4, 3, 4, 5, 5, 3, 3],
    "DORA_Metrics": [5, 5, 5, 5, 3],
    "Automation": [5, 4, 3, 3, 4, 3],
    "Platform_Engineering": [3, 3, 3, 2, 3],
    "Security_DevSecOps": [4, 4, 5, 4, 5, 4],
    "Middleware_Data": [4, 4, 3, 4, 3],
    "AIOps": [3, 3, 3, 3, 2],
    "SRE_Process": [5, 5, 5, 5, 4],
}

headers = [
    "Question",
    "Weight",
    "Value",
    "Score",
    "Criticality",
    "Evidence/Comments"
]

# ---------------------------------------------
# Create Assessment Sheets
# ---------------------------------------------
for domain, questions in domains.items():

    ws = wb.create_sheet(domain)
    ws.sheet_properties.tabColor = NAVY

    display_name = domain.replace("_", " ")
    add_banner(ws, f"{display_name} Assessment", 6)

    style_header_row(ws, headers, row=2, ncols=6)

    weight_validation = DataValidation(
        type="whole",
        operator="between",
        formula1="1",
        formula2="5"
    )
    weight_validation.add("B2:B500")

    value_validation = DataValidation(
        type="whole",
        operator="between",
        formula1="0",
        formula2="5"
    )
    value_validation.add("C2:C500")

    criticality_validation = DataValidation(
        type="list",
        formula1='"High,Medium,Low"'
    )
    criticality_validation.add("E2:E500")

    ws.add_data_validation(weight_validation)
    ws.add_data_validation(value_validation)
    ws.add_data_validation(criticality_validation)

    last_question_row = 1

    for row, (question, weight) in enumerate(
            zip(questions, domain_weights[domain]), start=3):
        q_cell = ws.cell(row, 1, question)
        q_cell.font = body_font
        q_cell.alignment = top_wrap
        q_cell.border = box

        for col_num in (2, 3, 4, 5):
            cell = ws.cell(row, col_num)
            cell.font = body_font
            cell.alignment = center_wrap
            cell.border = box

        ws.cell(row, 2).value = weight
        ws.cell(row, 3).value = None
        ws.cell(row, 4).value = f"=B{row}*C{row}"
        ws.cell(row, 4).number_format = "0"
        ws.cell(row, 5).value = None

        comment_cell = ws.cell(row, 6)
        comment_cell.font = body_font
        comment_cell.alignment = top_wrap
        comment_cell.border = box

        last_question_row = row

    score_row = last_question_row + 2

    for col_num in range(1, 7):
        cell = ws.cell(score_row, col_num)
        cell.fill = score_fill
        cell.font = Font(bold=True, color=NAVY)
        cell.border = box

    ws.cell(score_row, 1).value = "Domain Score %"
    ws.cell(score_row, 1).alignment = center_wrap
    score_cell = ws.cell(score_row, 4)
    score_cell.value = (
        f"=IF(SUM(B3:B{last_question_row})=0,\"\","
        f"SUM(D3:D{last_question_row})/"
        f"(SUM(B3:B{last_question_row})*5)*100)"
    )
    score_rows[domain] = score_row
    q_last_rows[domain] = last_question_row
    score_cell.number_format = "0.0"
    score_cell.alignment = center_wrap

    for row in range(3, score_row + 1):
        ws.row_dimensions[row].height = 28

    finish_sheet(
        ws,
        {"A": 72, "B": 9, "C": 9, "D": 10, "E": 14, "F": 38},
        print_rows="1:2"
    )
    ws.freeze_panes = "A3"

# ---------------------------------------------
# Risk Register
# ---------------------------------------------
risk = wb.create_sheet("Risk_Register")
risk.sheet_properties.tabColor = "C00000"

add_banner(risk, "Risk Register", 8)

risk_headers = [
    "Domain", "Severity", "Current Score", "Threshold",
    "Risk", "Recommendation", "Owner", "Status"
]
style_header_row(risk, risk_headers, row=2, ncols=8)

risk_rows = [
    ("Supportability", "Medium", "Limited troubleshooting capability and stale runbooks",
     "Improve log quality, centralize logs, and refresh runbooks"),
    ("Reliability", "High", "Frequent service instability and untracked error budgets",
     "Define SLIs/SLOs, track error budgets, and report MTTR/MTTD"),
    ("Observability", "Medium", "Blind spots in production telemetry",
     "Implement metrics, logs, traces correlation, and RUM"),
    ("Availability DR", "High", "Recovery objectives at risk",
     "Improve DR testing, failover automation, and backup validation"),
    ("Scalability", "Medium", "Capacity constraints under peak load",
     "Document TPS baselines, run load/stress tests, enable autoscaling"),
    ("Incident Management", "High", "Slow incident response and weak postmortems",
     "Establish on-call model, blameless postmortems, RCA tracking"),
    ("DORA Metrics", "Medium", "No visibility into delivery performance",
     "Instrument DORA metrics and review with engineering teams"),
    ("Automation", "Medium", "High manual effort and slow recovery",
     "Expand CI/CD, automated rollback, runbook automation, IaC"),
    ("Platform Engineering", "Medium", "Platform fragmentation and manual provisioning",
     "Adopt containers, GitOps, service catalog, and platform standards"),
    ("Security DevSecOps", "High", "Security control gaps in delivery pipeline",
     "Integrate SAST/DAST, secrets vaulting, vulnerability SLA remediation"),
    ("Middleware Data", "Medium", "Messaging and data layer reliability risks",
     "Monitor MQ/Kafka, govern schema evolution, automate replication checks"),
    ("AIOps", "Medium", "Alert noise and reactive operations",
     "Deploy event correlation, anomaly detection, and predictive alerts"),
    ("SRE Process", "Medium", "Undefined SRE operating model and unmanaged toil",
     "Formalize SRE model, SLO/error budget reviews, measure toil"),
]

last_risk_row = 2 + len(risk_rows)

for row, (domain, severity, risk_text, rec_text) in enumerate(risk_rows, start=3):
    vals = [
        domain, severity, None, "<75",
        risk_text, rec_text, "", "Open"
    ]
    for col_num, value in enumerate(vals, 1):
        cell = risk.cell(row, col_num, value)
        cell.font = body_font
        cell.border = box
        cell.alignment = left_wrap if col_num in (5, 6, 7) else center_wrap

    dash_last = len(domain_names) + 2
    score_c = risk.cell(row, 3)
    score_c.value = (
        f"=IFERROR(INDEX(Executive_Dashboard!$B$3:$B${dash_last},"
        f"MATCH(A{row},Executive_Dashboard!$A$3:$A${dash_last},0)),\"\")"
    )
    score_c.number_format = "0.0"

    risk.row_dimensions[row].height = 34

severity_dv = DataValidation(type="list", formula1='"High,Medium,Low"')
severity_dv.add(f"B3:B{last_risk_row + 50}")
risk.add_data_validation(severity_dv)

status_dv = DataValidation(type="list", formula1='"Open,In Progress,Closed"')
status_dv.add(f"H3:H{last_risk_row + 50}")
risk.add_data_validation(status_dv)

for txt, fill, fcolor in (
    ("High", red_fill, WHITE),
    ("Medium", orange_fill, WHITE),
    ("Low", green_fill, NAVY),
):
    risk.conditional_formatting.add(
        f"B3:B{last_risk_row + 50}",
        FormulaRule(formula=[f'B3="{txt}"'], fill=fill)
    )

finish_sheet(
    risk,
    {"A": 20, "B": 11, "C": 12, "D": 10, "E": 38,
     "F": 42, "G": 14, "H": 11},
    print_rows="1:2"
)

# ---------------------------------------------
# Recommendations
# ---------------------------------------------
rec = wb.create_sheet("Recommendations")
rec.sheet_properties.tabColor = "BF8F00"

add_banner(rec, "Improvement Recommendations", 2)

rec_headers = ["Domain", "Improvement Recommendation"]
style_header_row(rec, rec_headers, row=2, ncols=2)

for row, domain in enumerate(domain_names, start=3):
    c1 = rec.cell(row, 1, domain.replace("_", " "))
    c1.font = body_font
    c1.alignment = center_wrap
    c1.border = box

    c2 = rec.cell(
        row, 2,
        f'=IF(Executive_Dashboard!B{row}="","Awaiting assessment scores",'
        f'IF(Executive_Dashboard!B{row}<75,'
        f'"Prioritize improvements in {domain.replace("_", " ")} and create '
        f'a remediation roadmap.",'
        f'"Domain meets maturity target - maintain current practices."))'
    )
    c2.font = body_font
    c2.alignment = left_wrap
    c2.border = box
    rec.row_dimensions[row].height = 24

finish_sheet(
    rec,
    {"A": 25, "B": 95},
    print_rows="1:2"
)

# ---------------------------------------------
# Executive Dashboard
# ---------------------------------------------
dashboard = wb.create_sheet("Executive_Dashboard")
dashboard.sheet_properties.tabColor = "2E75B6"

add_banner(dashboard, "SRE Domain Maturity Dashboard", 2)

dashboard_headers = ["Domain", "Score"]
style_header_row(dashboard, dashboard_headers, row=2, ncols=2)

for row, domain in enumerate(domain_names, start=3):
    dashboard.cell(row, 1).value = domain.replace("_", " ")
    dashboard.cell(row, 1).font = body_font
    dashboard.cell(row, 1).alignment = left_wrap
    dashboard.cell(row, 1).border = box

    score_cell = dashboard.cell(row, 2)
    score_cell.value = f"='{domain}'!D{score_rows[domain]}"
    score_cell.number_format = "0.0"
    score_cell.font = body_font
    score_cell.alignment = center_wrap
    score_cell.border = box

last_domain_row = len(domain_names) + 2   # header row 2, domains 3..N+2
overall_row = last_domain_row + 2
maturity_row = overall_row + 1

dashboard.cell(overall_row, 1).value = "Overall Score"
dashboard.cell(overall_row, 2).value = (
    f"=IFERROR(AVERAGE(B3:B{last_domain_row}),\"\")"
)
dashboard.cell(maturity_row, 1).value = "Maturity"
dashboard.cell(maturity_row, 2).value = (
    f'=IF(B{overall_row}="","",'
    f'IF(B{overall_row}<50,"Initial",'
    f'IF(B{overall_row}<70,"Managed",'
    f'IF(B{overall_row}<85,"Reliable","Elite"))))'
)

for row in (overall_row, maturity_row):
    for col_num in (1, 2):
        cell = dashboard.cell(row, col_num)
        cell.fill = subheader_fill
        cell.font = Font(bold=True, color=NAVY)
        cell.border = box
        cell.alignment = center_wrap
    dashboard.cell(row, 2).number_format = "0.0"

# ---------------------------------------------
# Completion tracking
# ---------------------------------------------
total_questions = sum(q_last_rows[d] - 2 for d in domain_names)
completed_formula = "+".join(
    f"COUNT('{d}'!C3:C{q_last_rows[d]})" for d in domain_names
)

comp_row = maturity_row + 2
completion_rows = [
    ("Questions Completed", f"={completed_formula}", "0"),
    ("Total Questions", total_questions, "0"),
    ("Completion %",
     f'=IF(B{comp_row + 1}=0,"",B{comp_row}/B{comp_row + 1})',
     "0%"),
]
for i, (label, value, fmt) in enumerate(completion_rows):
    r = comp_row + i
    lc = dashboard.cell(r, 1, label)
    lc.fill = subheader_fill
    lc.font = Font(bold=True, color=NAVY)
    lc.border = box
    lc.alignment = center_wrap
    vc = dashboard.cell(r, 2, value)
    vc.font = body_font
    vc.border = box
    vc.alignment = center_wrap
    vc.number_format = fmt

# ---------------------------------------------
# Dashboard Chart
# ---------------------------------------------
chart = BarChart()
chart.title = "SRE Domain Scores"
chart.width = 16
chart.height = 9

data = Reference(
    dashboard,
    min_col=2,
    min_row=2,
    max_row=last_domain_row
)

cats = Reference(
    dashboard,
    min_col=1,
    min_row=3,
    max_row=last_domain_row
)

chart.add_data(data, titles_from_data=True)
chart.set_categories(cats)

dashboard.add_chart(chart, "D2")

# ---------------------------------------------
# RAG Formatting (aligned to V4 maturity bands)
# ---------------------------------------------
score_range = f"B3:B{last_domain_row}"

for op, formulas, fill in [
    ("greaterThanOrEqual", ["90"], green_fill),
    ("between", ["75", "89.99"], lgreen_fill),
    ("between", ["60", "74.99"], yellow_fill),
    ("between", ["40", "59.99"], orange_fill),
    ("lessThan", ["40"], red_fill),
]:
    dashboard.conditional_formatting.add(
        score_range,
        CellIsRule(operator=op, formula=formulas, fill=fill)
    )

finish_sheet(
    dashboard,
    {"A": 30, "B": 12, "C": 3, "D": 3, "E": 3, "F": 3},
    print_rows="1:2"
)
dashboard.freeze_panes = "A3"

# ---------------------------------------------
# Executive Summary
# ---------------------------------------------
summary = wb.create_sheet("Executive_Summary")
summary.sheet_properties.tabColor = "548235"

add_banner(summary, "Executive Summary", 4)

ws = summary
ws["A3"] = "Assessment Results"
ws["A3"].font = section_font

for col_num, h in enumerate(["Metric", "Value"], 1):
    cell = ws.cell(4, col_num, h)
    cell.fill = subheader_fill
    cell.font = Font(bold=True, color=NAVY)
    cell.border = box
    cell.alignment = center_wrap

metrics = [
    ("Overall Assessment Score", f"=Executive_Dashboard!B{overall_row}", "0.0"),
    ("Maturity Classification", f"=Executive_Dashboard!B{maturity_row}", None),
    ("Domains Below 70%", f"=COUNTIF(Executive_Dashboard!B3:B{last_domain_row},\"<70\")", "0"),
    ("Lowest Scoring Domain",
     f"=INDEX(Executive_Dashboard!A3:A{last_domain_row},"
     f"MATCH(MIN(Executive_Dashboard!B3:B{last_domain_row}),"
     f"Executive_Dashboard!B3:B{last_domain_row},0))", None),
    ("Lowest Domain Score", f"=MIN(Executive_Dashboard!B3:B{last_domain_row})", "0.0"),
    ("Assessment Date", "=TODAY()", "yyyy-mm-dd"),
]

for i, (label, formula, fmt) in enumerate(metrics, start=5):
    c1 = ws.cell(i, 1, label)
    c1.font = label_font
    c1.border = box
    c1.alignment = left_wrap

    c2 = ws.cell(i, 2, formula)
    c2.font = body_font
    c2.border = box
    c2.alignment = center_wrap
    if fmt:
        c2.number_format = fmt
    ws.row_dimensions[i].height = 24

ws["A12"] = "Review Recommendations"
ws["A12"].font = section_font
ws["A14"] = ("Focus on domains scoring below 70%. "
             "See Risk_Register for prioritized risks and "
             "Recommendations for domain-level improvement actions.")
ws["A14"].font = body_font
ws["A14"].alignment = left_wrap
ws.merge_cells("A14:D14")
ws.row_dimensions[14].height = 40

finish_sheet(
    summary,
    {"A": 30, "B": 30, "C": 14, "D": 14},
    print_rows="1:2"
)
ws.sheet_view.showGridLines = False

# ---------------------------------------------
# Save Workbook
# ---------------------------------------------
wb.properties.title = "Enterprise SRE Assessment Framework"
wb.properties.creator = "Enterprise SRE Assessment Framework"

wb.save(
    "Enterprise_SRE_Assessment_Framework.xlsx"
)

print(
    "Workbook created successfully."
)
