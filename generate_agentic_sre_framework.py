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

header_font = Font(color=WHITE, bold=True, size=11)
banner_font = Font(color=WHITE, bold=True, size=14)
section_font = Font(color=NAVY, bold=True, size=12)
label_font = Font(bold=True, color=GRAY)
body_font = Font(size=11)

thin_side = Side(style="thin", color=BORDER_GRAY)
box = Border(left=thin_side, right=thin_side,
             top=thin_side, bottom=thin_side)

center_wrap = Alignment(horizontal="center", vertical="center", wrap_text=True)
left_wrap = Alignment(horizontal="left", vertical="center", wrap_text=True)
top_wrap = Alignment(horizontal="left", vertical="top", wrap_text=True)

ASSESSMENT_SHEET = "Agentic SRE Assessment"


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
# Sheet 0: Instructions
# =============================================
ws = wb.active
ws.title = "Instructions"
ws.sheet_properties.tabColor = "7F7F7F"

add_banner(ws, "Agentic SRE Assessment - How to Complete", 4)

ws["A3"] = "Scoring Guide"
ws["A3"].font = section_font
scoring_rows = [
    ("Weight", "Criticality of the capability (1-5). Prefilled per rationale."),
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

ws["A23"] = ("Weighting rationale: 5 = governance/security/reliability "
             "critical for autonomous action (NIST AI RMF, EU AI Act, "
             "Google SRE error budgets applied to agents); "
             "4 = core agentic capability; 3 = supporting; 2 = emerging.")
ws["A23"].font = Font(italic=True, color=GRAY, size=10)
ws["A23"].alignment = left_wrap
ws.merge_cells("A23:D23")
ws.row_dimensions[23].height = 40

ws["A24"] = ("Notes: Score of 5 (Green) requires documented evidence. "
             "Agent actions that modify production are still changes - "
             "DORA change-failure-rate discipline applies.")
ws["A24"].font = Font(italic=True, color=GRAY)
ws["A24"].alignment = left_wrap
ws.merge_cells("A24:D24")
ws.row_dimensions[24].height = 30

ws["A26"] = "References"
ws["A26"].font = section_font
references = [
    "NIST AI Risk Management Framework (AI RMF 1.0, 2023): govern, map, "
    "measure, manage AI risks",
    "EU Artificial Intelligence Act (2024): risk-based AI obligations, "
    "transparency and high-risk system requirements",
    "Google SRE Book - Beyer et al. (O'Reilly, 2016): SLOs, error "
    "budgets, toil - principles that extend to autonomous agents",
    "Accelerate - Forsgren, Humble, Kim (2018) / DORA: change failure "
    "rate and MTTR apply to agent-initiated changes",
    "Model Context Protocol (MCP) specification and agentic AI "
    "engineering practices (Anthropic, OpenAI agent guidance)",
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
# Question Bank: pillar -> [(area, question, weight)]
# =============================================
pillars = {
    "AI Strategy & Governance": [
        ("Use-Case Pipeline", "Is there a prioritized pipeline of AI/agentic use cases tied to SRE outcomes?", 4),
        ("AI Policy", "Is an approved AI usage and autonomy policy defined?", 5),
        ("Model Risk Management", "Is a model/agent risk management framework in place?", 5),
        ("Data Governance", "Is data governance defined for AI inputs, prompts and outputs?", 4),
        ("Responsible AI", "Are AI ethics and responsibility guidelines documented?", 4),
        ("AI ROI Tracking", "Is ROI or value tracking implemented for AI initiatives?", 3),
    ],
    "Agentic Operations": [
        ("Incident Triage", "Are AI agents used for incident triage and classification?", 5),
        ("Auto-Remediation", "Is guarded auto-remediation implemented for known failure modes?", 5),
        ("Runbook Assistant", "Is an AI runbook/copilot assistant available to engineers?", 4),
        ("ChatOps Integration", "Are agents integrated into ChatOps incident channels?", 4),
        ("Human-in-the-Loop", "Is human approval required for critical or production-changing agent actions?", 5),
        ("Low-Confidence Escalation", "Is there a defined escalation path when agent confidence is low?", 5),
    ],
    "LLM/AI Observability": [
        ("Prompt Telemetry", "Are prompts, completions and agent traces collected?", 5),
        ("AI Metrics", "Are LLM metrics (latency, tokens, cost) tracked per use case?", 4),
        ("Eval Datasets", "Are evaluation datasets maintained for agents and prompts?", 4),
        ("Drift Detection", "Is model/prompt drift detection implemented?", 4),
        ("Decision Audit Trail", "Is every agent decision and action logged for audit?", 4),
        ("AI Dashboards", "Are dashboards available for AI system health and usage?", 3),
    ],
    "Reliability of AI Systems": [
        ("AI SLIs/SLOs", "Are SLIs/SLOs defined for AI-powered features and agents?", 5),
        ("Hallucination Guardrails", "Are hallucination and unsafe-output guardrails implemented?", 5),
        ("Human Fallback", "Is there a tested fallback to manual/human operation?", 4),
        ("Regression Testing", "Are regression tests maintained for prompts and models?", 4),
        ("Version Control", "Are prompts, models and agent configs version controlled?", 4),
        ("AI Incident Process", "Does the incident process cover AI/agent failures?", 4),
    ],
    "Security & Compliance": [
        ("Prompt Injection Defense", "Are prompt injection and jailbreak defenses implemented?", 5),
        ("Data Leakage Controls", "Are DLP controls applied to LLM inputs and outputs?", 5),
        ("Secrets Isolation", "Are secrets excluded from LLM/agent context?", 5),
        ("AI-BOM", "Is an AI bill of materials / model inventory maintained?", 4),
        ("AI RMF / AI Act", "Is alignment assessed against NIST AI RMF or EU AI Act?", 4),
        ("Vendor Risk", "Are third-party LLM/agent vendors risk-assessed?", 4),
    ],
    "Tooling & Integration": [
        ("MCP / Tool Use", "Is a tool-use framework (e.g., MCP) adopted for agent connectivity?", 4),
        ("API Integrations", "Do agents integrate with ITSM, monitoring and CI/CD systems?", 4),
        ("Agent Orchestration", "Is an agent orchestration platform used?", 4),
        ("Agent Identity (NHI)", "Are non-human identities and access controls defined for agents?", 5),
        ("Agent Sandbox", "Is there a sandbox/test environment for agent actions?", 4),
        ("SRE Tool Integration", "Are agents integrated with existing SRE tooling?", 3),
    ],
    "Cost & Performance (FinOps AI)": [
        ("Token Tracking", "Is token usage tracked per use case and team?", 4),
        ("Cost per Resolution", "Is AI cost per resolved incident measured?", 4),
        ("Latency Budgets", "Are LLM latency budgets defined per use case?", 3),
        ("Model Routing", "Is model routing (small vs frontier) implemented for cost?", 3),
        ("Capacity Optimization", "Are reserved capacity/commit discounts evaluated?", 3),
        ("AI Showback", "Is AI spend allocated/showback to consuming teams?", 3),
    ],
    "Adoption & Measurement": [
        ("Toil Reduction", "Is toil reduction from AI adoption measured?", 5),
        ("MTTA Improvement", "Is improvement in mean time to acknowledge tracked?", 4),
        ("Agent Coverage", "Is agent coverage (% of incidents/tasks touched) measured?", 4),
        ("Auto-Resolution Rate", "Is the auto-resolution rate measured and trended?", 4),
        ("DORA for Agents", "Are agent-initiated changes tracked in DORA metrics?", 4),
        ("AI-SRE Reviews", "Are quarterly AI-SRE adoption reviews conducted?", 4),
    ],
}

pillar_names = list(pillars.keys())
question_count = sum(len(v) for v in pillars.values())
assert question_count == 48, f"Expected 48 questions, got {question_count}"

# Weight rationale (citable):
# 5 = governance/security/reliability-critical for autonomous action
#     (NIST AI RMF, EU AI Act, Google SRE error budgets applied to agents)
# 4 = core agentic capability; 3 = supporting; 2 = emerging
weight_overrides = {
    "AI Strategy & Governance": [4, 5, 5, 4, 4, 3],
    "Agentic Operations": [5, 5, 4, 4, 5, 5],
    "LLM/AI Observability": [5, 4, 4, 4, 4, 3],
    "Reliability of AI Systems": [5, 5, 4, 4, 4, 4],
    "Security & Compliance": [5, 5, 5, 4, 4, 4],
    "Tooling & Integration": [4, 4, 4, 5, 4, 3],
    "Cost & Performance (FinOps AI)": [4, 4, 3, 3, 3, 3],
    "Adoption & Measurement": [5, 4, 4, 4, 4, 4],
}

# =============================================
# Sheet 1: Agentic SRE Assessment
# =============================================
ws = wb.create_sheet(ASSESSMENT_SHEET)
ws.sheet_properties.tabColor = NAVY

add_banner(ws, "Agentic SRE Assessment", 10)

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
    for idx, (area, question, _w) in enumerate(items):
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

last_q_row = row - 1          # 50
overall_row = last_q_row + 2  # 52
maturity_row = overall_row + 1

for col_num in range(1, 11):
    cell = ws.cell(overall_row, col_num)
    cell.fill = score_fill
    cell.font = Font(bold=True, color=NAVY)
    cell.border = box
ws.cell(overall_row, 4).value = "Overall Score %"
ws.cell(overall_row, 4).alignment = center_wrap
ov = ws.cell(overall_row, 7)
ov.value = f"=SUM(G3:G{last_q_row})/(SUM(E3:E{last_q_row})*5)*100"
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

for txt, fill in (("Green", green_fill), ("Amber", yellow_fill), ("Red", red_fill)):
    ws.conditional_formatting.add(
        f"H3:H{last_q_row}",
        FormulaRule(formula=[f'H3="{txt}"'], fill=fill)
    )

finish_sheet(
    ws,
    {"A": 6, "B": 26, "C": 24, "D": 58, "E": 9,
     "F": 11, "G": 12, "H": 11, "I": 26, "J": 26},
    print_rows="1:2"
)
ws.freeze_panes = "A3"

# =============================================
# Sheet 2: AI-Ops Scorecard
# =============================================
scorecard = wb.create_sheet("AI-Ops Scorecard")
scorecard.sheet_properties.tabColor = "2E75B6"

add_banner(scorecard, "AI-Ops Scorecard", 7)

sc_headers = [
    "Metric", "Focus Area", "Target", "Actual",
    "Status", "Owner", "Comments"
]
style_header_row(scorecard, sc_headers, row=2)

ai_metrics = [
    ("Agent MTTA", "Customer", "< 5 min"),
    ("Auto-Remediation Rate", "Customer", "> 60%"),
    ("Escalation-to-Human Rate", "Customer", "< 30%"),
    ("Hallucination / Incorrect Action Rate", "Customer", "< 2%"),
    ("Eval Pass Rate", "Customer", "> 95%"),
    ("AI Cost per Resolved Incident", "Operational", "Tracked & optimized"),
    ("Agent Coverage (% incidents touched)", "Operational", "> 50%"),
    ("Token Cost per Workflow", "Operational", "Tracked per use case"),
    ("Prompt/Model Change Lead Time", "Operational", "< 1 day"),
    ("AI Incident RCA Completion", "Operational", "100%"),
]

status_dv = DataValidation(type="list",
                           formula1='"Green,Amber,Red"')
status_dv.add("E2:E500")
scorecard.add_data_validation(status_dv)

row = 3
for metric, focus, target in ai_metrics:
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
    {"A": 34, "B": 14, "C": 24, "D": 16, "E": 10,
     "F": 14, "G": 34},
    print_rows="1:2"
)
scorecard.freeze_panes = "A3"

# =============================================
# Sheet 3: Dashboard
# =============================================
dashboard = wb.create_sheet("Dashboard")
dashboard.sheet_properties.tabColor = "548235"

add_banner(dashboard, "Agentic SRE Maturity Dashboard", 5)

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
    st.value = f'=IF(B{r}>=75,"Green",IF(B{r}>=60,"Amber","Red"))'
    st.font = body_font
    st.alignment = center_wrap
    st.border = box

last_dom_row = 2 + len(pillar_names)   # 10

dashboard.cell(13, 1).value = "Overall Maturity Score"
dashboard.cell(13, 2).value = f"={S}!G{overall_row}"
dashboard.cell(13, 2).number_format = "0.0"
dashboard.cell(14, 1).value = "Maturity Classification"
dashboard.cell(14, 2).value = (
    f'=IF(B13<40,"Traditional Operations",'
    f'IF(B13<60,"DevOps Emerging",'
    f'IF(B13<75,"SRE Adopting",'
    f'IF(B13<90,"Mature SRE","Elite SRE Organization"))))'
)
for r in (13, 14):
    for col in (1, 2):
        c = dashboard.cell(r, col)
        c.fill = subheader_fill
        c.font = Font(bold=True, color=NAVY)
        c.border = box
        c.alignment = center_wrap

# RAG summary
rags = [("Green", "63BE7B", WHITE), ("Amber", "FFEB84", NAVY), ("Red", "F8696B", WHITE)]
dashboard.cell(2, 5, "RAG Summary").font = Font(bold=True, color=NAVY)
for i, (label, color, fcolor) in enumerate(rags):
    rr = 3 + i
    dashboard.cell(rr, 5, label).font = body_font
    dashboard.cell(rr, 5).border = box
    dashboard.cell(rr, 5).alignment = center_wrap
    cnt = dashboard.cell(
        rr, 6,
        f'=COUNTIF({S}!$H$3:$H${last_q_row},"{label}")'
    )
    cnt.font = Font(bold=True, color=fcolor)
    cnt.fill = PatternFill("solid", fgColor=color)
    cnt.border = box
    cnt.alignment = center_wrap

# Pillar score RAG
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
chart.title = "Agentic SRE Pillar Scores"
chart.width = 16
chart.height = 9
data = Reference(dashboard, min_col=2, min_row=2, max_row=last_dom_row)
cats = Reference(dashboard, min_col=1, min_row=3, max_row=last_dom_row)
chart.add_data(data, titles_from_data=True)
chart.set_categories(cats)
dashboard.add_chart(chart, "H2")

finish_sheet(
    dashboard,
    {"A": 30, "B": 12, "C": 10, "D": 3, "E": 12, "F": 8,
     "G": 3, "H": 3},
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
    ("Overall Score %", "=Dashboard!B13", "0.0"),
    ("Maturity Rating", "=Dashboard!B14", None),
    ("Questions Assessed", f"=COUNTA('{ASSESSMENT_SHEET}'!$F$3:$F${last_q_row})", "0"),
    ("Completion %", f"=COUNTA('{ASSESSMENT_SHEET}'!$F$3:$F${last_q_row})/48", "0%"),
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

summary["A14"] = "Strengths (Top Pillars)"
summary["A14"].font = section_font
style_subheader_row(summary, ["Rank", "Pillar", "Score %"], row=15)

for i in range(1, 4):
    r = 15 + i
    summary.cell(r, 1).value = i
    summary.cell(
        r, 2,
        f"=INDEX(Dashboard!$A$3:$A${last_dom_row},"
        f"MATCH(LARGE(Dashboard!$B$3:$B${last_dom_row},{i}),"
        f"Dashboard!$B$3:$B${last_dom_row},0))"
    )
    sc = summary.cell(
        r, 3,
        f"=LARGE(Dashboard!$B$3:$B${last_dom_row},{i})"
    )
    sc.number_format = "0.0"
    for col in (1, 2, 3):
        c = summary.cell(r, col)
        c.font = body_font
        c.border = box
        c.alignment = center_wrap
    summary.row_dimensions[r].height = 24

summary["A20"] = "Improvement Areas (Bottom Pillars)"
summary["A20"].font = section_font
style_subheader_row(summary, ["Rank", "Pillar", "Score %"], row=21)

for i in range(1, 4):
    r = 21 + i
    summary.cell(r, 1).value = i
    summary.cell(
        r, 2,
        f"=INDEX(Dashboard!$A$3:$A${last_dom_row},"
        f"MATCH(SMALL(Dashboard!$B$3:$B${last_dom_row},{i}),"
        f"Dashboard!$B$3:$B${last_dom_row},0))"
    )
    sc = summary.cell(
        r, 3,
        f"=SMALL(Dashboard!$B$3:$B${last_dom_row},{i})"
    )
    sc.number_format = "0.0"
    for col in (1, 2, 3):
        c = summary.cell(r, col)
        c.font = body_font
        c.border = box
        c.alignment = center_wrap
    summary.row_dimensions[r].height = 24

summary["A26"] = "Recommendations"
summary["A26"].font = section_font
summary["A28"] = (
    "Prioritize Security & Compliance and Reliability of AI Systems "
    "before expanding agent autonomy. Require human-in-the-loop approval "
    "for all production-changing agent actions, maintain eval datasets, "
    "and track agent actions in DORA metrics. Target: Mature SRE (75%+)."
)
summary["A28"].font = body_font
summary["A28"].alignment = left_wrap
summary.merge_cells("A28:D28")
summary.row_dimensions[28].height = 45

finish_sheet(
    summary,
    {"A": 28, "B": 36, "C": 12, "D": 14},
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
    ("Agentic Operations", "Agent takes unauthorized or incorrect production action", "High",
     "Enforce guardrails, approval workflows and sandbox testing before autonomy", "", "Open"),
    ("Security & Compliance", "Prompt injection leads to data exfiltration or misuse", "High",
     "Implement input/output filtering, least-privilege agent identity, red-teaming", "", "Open"),
    ("Reliability of AI Systems", "Bad auto-remediation causes incident amplification", "High",
     "Require eval pass rates, canary agent actions and instant rollback", "", "Open"),
    ("LLM/AI Observability", "Model or prompt drift degrades agent quality undetected", "Medium",
     "Deploy drift detection, eval dashboards and alerting on quality metrics", "", "Open"),
    ("Security & Compliance", "Sensitive data leaked through LLM prompts/outputs", "High",
     "Apply DLP to LLM traffic, secrets isolation, data classification", "", "Open"),
    ("Cost & Performance (FinOps AI)", "Unbounded token consumption drives cost overruns", "Medium",
     "Set per-use-case budgets, model routing, and spend alerts", "", "Open"),
    ("Adoption & Measurement", "Over-reliance erodes human operational expertise", "Medium",
     "Maintain manual fallback drills and hybrid on-call rotation", "", "Open"),
    ("Tooling & Integration", "Agent non-human identity sprawl creates access risk", "Medium",
     "Centralize agent IAM, rotate credentials, audit agent access quarterly", "", "Open"),
    ("AI Strategy & Governance", "Autonomy deployed without approved AI policy or risk assessment", "High",
     "Gate agent deployment on AI policy sign-off and MRM review", "", "Open"),
    ("Agentic Operations", "Low-confidence agent actions silently fail or loop", "Medium",
     "Define confidence thresholds and mandatory human escalation paths", "", "Open"),
]

for i, values in enumerate(risk_rows):
    r = 3 + i
    for col_num, val in enumerate(values, 1):
        cell = risk.cell(r, col_num, val)
        cell.font = body_font
        cell.border = box
        cell.alignment = left_wrap if col_num in (2, 4, 5) else center_wrap
    risk.row_dimensions[r].height = 32

last_risk_row = 2 + len(risk_rows)

sev_dv = DataValidation(type="list", formula1='"High,Medium,Low"')
sev_dv.add(f"D3:D{last_risk_row + 50}")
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
        f"D3:D{last_risk_row + 50}",
        FormulaRule(formula=[f'D3="{txt}"'], fill=fill)
    )

finish_sheet(
    risk,
    {"A": 28, "B": 48, "C": 11, "D": 55, "E": 14, "F": 11},
    print_rows="1:2"
)
risk.freeze_panes = "A3"

# =============================================
# Sheet 6: Guiding Principles
# =============================================
principles = wb.create_sheet("Guiding Principles")
principles.sheet_properties.tabColor = "7030A0"

add_banner(principles, "Agentic SRE Guiding Principles", 4)

principles["A3"] = "Guiding Principles"
principles["A3"].font = section_font
style_subheader_row(
    principles,
    ["Principle", "Principle Statement", "Practical Application"],
    row=4
)

principle_rows = [
    ("Human-in-the-Loop for Critical Actions",
     "Agents may observe and recommend freely; production-changing actions require human approval.",
     "Implement approval gates for restarts, deploys, scaling and data changes."),
    ("Guardrails Before Autonomy",
     "Autonomy is earned through demonstrated guardrail coverage, not granted by default.",
     "Require eval pass rates, sandbox tests and rollback paths before enabling auto-remediation."),
    ("Evals Before Production",
     "Every agent ships with maintained evaluation datasets and quality gates.",
     "Block releases when eval scores regress; track hallucination and incorrect-action rates."),
    ("Least-Privilege Agent Identity",
     "Agents receive only the minimum access required for their function.",
     "Issue scoped non-human identities, rotate credentials, audit agent access quarterly."),
    ("Observable Agents",
     "Every agent prompt, decision, tool call and action is logged and traceable.",
     "Collect prompt/trace telemetry and alert on anomalous agent behavior."),
    ("Error Budgets Apply to Agents",
     "Agentic reliability is managed with the same SLO/error-budget discipline as services.",
     "Define agent SLIs (correctness, latency, cost) and freeze autonomy on budget exhaustion."),
    ("Continuous Red-Teaming",
     "Agent security is validated continuously, not assessed once.",
     "Run scheduled prompt-injection, jailbreak and data-exfiltration exercises."),
]

for i, (name, statement, application) in enumerate(principle_rows):
    r = 5 + i
    for col_num, val in enumerate((name, statement, application), 1):
        cell = principles.cell(r, col_num, val)
        cell.font = body_font
        cell.border = box
        cell.alignment = left_wrap if col_num > 1 else center_wrap
    principles.row_dimensions[r].height = 42

principles["A13"] = "Autonomy Maturity Path"
principles["A13"].font = section_font
style_subheader_row(
    principles,
    ["Level", "Description", "", ""],
    row=14
)

autonomy_rows = [
    ("Level 1 - Copilot",
     "AI assists humans: summarization, runbook lookup, drafting. No production actions."),
    ("Level 2 - Assisted Automation",
     "Agents execute pre-approved, low-risk runbooks with full logging and human notification."),
    ("Level 3 - Guarded Autonomy",
     "Agents auto-remediate known failure modes within guardrails; escalate on uncertainty."),
    ("Level 4 - Supervised Autonomy",
     "Agents handle multi-step incident response end-to-end; humans review outcomes and exceptions."),
    ("Level 5 - Sovereign Operations",
     "Agents operate services autonomously within SLO/error-budget policy; humans set policy and audit."),
]

for i, (level, desc) in enumerate(autonomy_rows):
    r = 15 + i
    c1 = principles.cell(r, 1, level)
    c1.font = body_font
    c1.border = box
    c1.alignment = center_wrap
    c2 = principles.cell(r, 2, desc)
    c2.font = body_font
    c2.border = box
    c2.alignment = left_wrap
    principles.merge_cells(start_row=r, start_column=2,
                           end_row=r, end_column=4)
    principles.row_dimensions[r].height = 34

finish_sheet(
    principles,
    {"A": 34, "B": 55, "C": 14, "D": 14},
    print_rows="1:2"
)

# =============================================
# Save Workbook
# =============================================
wb.properties.title = "Agentic SRE Assessment Framework"
wb.properties.creator = "Enterprise SRE Assessment Framework"

wb.save("Agentic_SRE_Assessment_Framework.xlsx")
print("Workbook created successfully.")
