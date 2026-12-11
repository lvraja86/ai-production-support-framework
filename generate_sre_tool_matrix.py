from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation

NAVY = "1F4E78"
LIGHT_BLUE = "D9E2F3"
PALE_BLUE = "EAF0F8"
GRAY = "595959"
WHITE = "FFFFFF"
BORDER_GRAY = "BFBFBF"

header_fill = PatternFill("solid", fgColor=NAVY)
subheader_fill = PatternFill("solid", fgColor=LIGHT_BLUE)
banner_fill = PatternFill("solid", fgColor=NAVY)

green_fill = PatternFill("solid", fgColor="63BE7B")
yellow_fill = PatternFill("solid", fgColor="FFEB84")
orange_fill = PatternFill("solid", fgColor="F4B084")

header_font = Font(color=WHITE, bold=True, size=11)
banner_font = Font(color=WHITE, bold=True, size=14)
section_font = Font(color=NAVY, bold=True, size=12)
body_font = Font(size=11)

thin_side = Side(style="thin", color=BORDER_GRAY)
box = Border(left=thin_side, right=thin_side,
             top=thin_side, bottom=thin_side)

center_wrap = Alignment(horizontal="center", vertical="center", wrap_text=True)
left_wrap = Alignment(horizontal="left", vertical="center", wrap_text=True)


def style_header_row(ws, headers, row=1):
    for col_num, header in enumerate(headers, 1):
        cell = ws.cell(row, col_num, header)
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


def finish_sheet(ws, widths):
    for col_letter, width in widths.items():
        ws.column_dimensions[col_letter].width = width
    ws.sheet_view.showGridLines = False
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True


wb = Workbook()

# Layer, Capability, Purpose, Tools, Mandatory, Assessment Question
rows = [
    # ---------------- Governance ----------------
    ("Governance", "ITSM", "Incident/Problem/Change management",
     "ServiceNow, Jira Service Management, BMC Remedy, ManageEngine",
     "Yes", "Is ITSM integrated with operational governance?"),
    ("Governance", "GRC / Compliance", "Policy, audit and control management",
     "ServiceNow GRC, Archer, AuditBoard, Vanta, Drata",
     "Recommended", "Are compliance controls monitored and evidenced?"),
    ("Governance", "Knowledge / Runbooks", "Operational documentation",
     "Confluence, Notion, Backstage, SharePoint, GitBook",
     "Recommended", "Are runbooks centrally maintained and current?"),
    ("Governance", "ChatOps / Collaboration", "Incident collaboration and comms",
     "Microsoft Teams, Slack, Mattermost, Zoom",
     "Recommended", "Is incident communication standardized and centralized?"),

    # ---------------- Delivery ----------------
    ("Delivery", "Source Control", "Code management and review",
     "GitHub, GitLab, Bitbucket, Azure Repos",
     "Yes", "Is source code centrally managed?"),
    ("Delivery", "CI/CD", "Build, test and deploy automation",
     "Jenkins, GitHub Actions, GitLab CI, Azure DevOps, CircleCI, Argo CD",
     "Yes", "Is CI/CD implemented for deployments?"),
    ("Delivery", "Artifact Registry", "Binary and container artifact storage",
     "Sonatype Nexus, JFrog Artifactory, AWS ECR, Azure ACR, Docker Hub",
     "Recommended", "Are build artifacts managed and versioned?"),
    ("Delivery", "Feature Management", "Release flags and progressive rollout",
     "LaunchDarkly, Unleash, Flagsmith, Azure App Config",
     "Recommended", "Are releases decoupled from deployment via feature flags?"),
    ("Delivery", "API Management", "API gateway, policy and lifecycle",
     "Apigee, Kong, Azure API Management, AWS API Gateway, Tyk",
     "Recommended", "Are APIs governed through an API management layer?"),

    # ---------------- Platform ----------------
    ("Platform", "IaC", "Infrastructure provisioning as code",
     "Terraform, OpenTofu, AWS CloudFormation, Azure Bicep/ARM, Pulumi, Crossplane",
     "Yes", "Is infrastructure managed as code?"),
    ("Platform", "Config Management", "Server and application configuration",
     "Ansible, Chef, Puppet, SaltStack, AWS SSM, Azure Automation",
     "Yes", "Is configuration managed as code?"),
    ("Platform", "Container Platform", "Container orchestration",
     "Kubernetes, OpenShift, Amazon ECS/EKS, Azure AKS, Google GKE",
     "Yes", "Are workloads containerized and orchestrated?"),
    ("Platform", "Service Mesh", "Service-to-service traffic management",
     "Istio, Linkerd, Consul Connect, AWS App Mesh",
     "Advanced", "Is service mesh used for traffic and security policy?"),
    ("Platform", "Secrets Management", "Credential and key vaulting",
     "HashiCorp Vault, Azure Key Vault, AWS Secrets Manager, CyberArk",
     "Yes", "Are secrets securely stored and rotated?"),
    ("Platform", "Chaos Engineering", "Failure injection and resilience testing",
     "Gremlin, LitmusChaos, Chaos Monkey, AWS FIS, Steadybit",
     "Recommended", "Are failure simulation exercises conducted?"),
    ("Platform", "Backup & DR", "Data protection and recovery",
     "Veeam, Rubrik, Commvault, Cohesity, AWS Backup, Azure Backup, Zerto",
     "Yes", "Are backups tested and DR validated regularly?"),
    ("Platform", "CDN / Edge", "Content delivery and edge security",
     "Cloudflare, Akamai, Fastly, AWS CloudFront, Azure Front Door",
     "Recommended", "Is edge delivery protected and performant?"),

    # ---------------- Observability ----------------
    ("Observability", "APM / Metrics", "Application performance and metrics",
     "Dynatrace, Datadog, New Relic, Splunk Observability, AppDynamics, Grafana",
     "Yes", "Are Golden Signals monitored for all critical services?"),
    ("Observability", "Metrics Backend", "Time-series metrics storage",
     "Prometheus, Grafana Mimir/Thanos, InfluxDB, CloudWatch, Datadog Metrics",
     "Yes", "Is infrastructure and application metric data collected?"),
    ("Observability", "Log Analytics", "Centralized log management",
     "Splunk, ELK/OpenSearch, Sumo Logic, Datadog Logs, Graylog, Loki",
     "Yes", "Are logs centrally collected and searchable?"),
    ("Observability", "Distributed Tracing", "End-to-end request tracing",
     "Jaeger, Zipkin, Grafana Tempo, Datadog APM, New Relic, Honeycomb, OpenTelemetry",
     "Yes", "Is distributed tracing implemented end-to-end?"),
    ("Observability", "Real User Monitoring", "Browser/mobile user telemetry",
     "Datadog RUM, New Relic Browser, Dynatrace RUM, Catchpoint",
     "Recommended", "Is Real User Monitoring enabled?"),
    ("Observability", "Synthetic Monitoring", "Proactive journey testing",
     "Datadog Synthetic, Catchpoint, ThousandEyes, Pingdom, Grafana Synthetic",
     "Recommended", "Are critical journeys monitored synthetically?"),
    ("Observability", "eBPF / Infra Monitoring", "Kernel-level infrastructure telemetry",
     "Dynatrace, Datadog, Groundcover, Pixie, Cisco Tetration",
     "Advanced", "Is deep infrastructure telemetry available?"),

    # ---------------- Event & Incident ----------------
    ("Event Mgmt", "Alert Correlation", "Noise reduction and event grouping",
     "Moogsoft (Dell), BigPanda, PagerDuty AIOps, Opsgenie AI",
     "Recommended", "Is alert correlation used to reduce noise?"),
    ("Event Mgmt", "On-Call / Notification", "Alerting, escalation and paging",
     "PagerDuty, Opsgenie, VictorOps, Microsoft Teams, Slack",
     "Yes", "Are notifications automated and on-call supported?"),
    ("Event Mgmt", "IT Ops / AIOps", "AI-driven anomaly detection and remediation",
     "PagerDuty AIOps, Moogsoft, BigPanda, Datadog Bits AI, AWS DevOps Guru, Resolve.ai",
     "Advanced", "Are AI-driven recommendations used in operations?"),

    # ---------------- Security ----------------
    ("Security", "SIEM", "Security information and event management",
     "Microsoft Sentinel, Splunk Enterprise Security, IBM QRadar, Elastic Security, Sumo Logic",
     "Yes", "Are security events monitored centrally?"),
    ("Security", "SOAR", "Security orchestration and automated response",
     "Splunk SOAR, Tines, Swimlane, Cortex XSOAR",
     "Recommended", "Are security responses automated where possible?"),
    ("Security", "EDR / XDR", "Endpoint detection and response",
     "CrowdStrike Falcon, SentinelOne, Microsoft Defender for Endpoint, Palo Alto Cortex XDR",
     "Recommended", "Are endpoints protected with EDR/XDR?"),
    ("Security", "CSPM / CWPP", "Cloud security posture and workload protection",
     "Wiz, Prisma Cloud, Orca Security, AWS Security Hub, Microsoft Defender for Cloud",
     "Recommended", "Is cloud security posture continuously assessed?"),
    ("Security", "AppSec / ASPM", "SAST/DAST/SCA and vulnerability management",
     "Checkmarx, Snyk, Veracode, Qualys, Tenable, SonarQube, Wiz",
     "Yes", "Are SAST/DAST scans integrated into CI/CD?"),

    # ---------------- FinOps ----------------
    ("FinOps", "Cloud Cost Management", "Cost visibility, allocation and optimization",
     "CloudHealth (VMware), Apptio Cloudability, CloudZero, AWS Cost Explorer, Azure Cost Management, Kubecost, Vantage",
     "Recommended", "Is cloud cost tracked and allocated by service?"),

    # ---------------- Agentic AI / AI SRE ----------------
    ("Agentic AI", "Agentic SRE Platforms", "Autonomous incident triage and remediation agents",
     "Resolve.ai, Traversal, Shoreline, Datadog Bits AI, PagerDuty Copilot",
     "Recommended", "Are AI agents used for incident triage and auto-remediation?"),
    ("Agentic AI", "Cloud-Native AI SRE", "Hyperscaler AI SRE assistants",
     "AWS DevOps Guru & Amazon Q Developer, Azure SRE Agent & Copilot, Google Gemini for Google Cloud",
     "Recommended", "Are cloud-provider AI SRE capabilities leveraged?"),
    ("Agentic AI", "ITSM AI Agents", "Enterprise workflow and employee-support agents",
     "ServiceNow AI Agent Orchestration & Now Assist, Moveworks, UiPath Agentic, Microsoft Copilot Studio",
     "Recommended", "Are agents integrated with ITSM and employee workflows?"),
    ("Agentic AI", "Agent Frameworks", "Build and orchestrate custom agents",
     "LangChain/LangGraph, CrewAI, Microsoft AutoGen, OpenAI Agents SDK, Semantic Kernel",
     "Advanced", "Is an agent orchestration framework adopted?"),
    ("Agentic AI", "MCP / Tool Connectivity", "Standard protocol connecting agents to tools/data",
     "Model Context Protocol (MCP), Composio, Arcade.dev, custom MCP servers",
     "Advanced", "Do agents connect to tools via a standard protocol (e.g., MCP)?"),
    ("Agentic AI", "LLM Observability & Evals", "Prompt/trace telemetry, evals and quality gates",
     "LangSmith, Langfuse, Arize Phoenix, Helicone, Braintrust, W&B Weave, DeepEval, promptfoo",
     "Yes", "Are prompts, traces and eval results monitored?"),
    ("Agentic AI", "AI Guardrails & Safety", "Runtime protection against injection and unsafe output",
     "NVIDIA NeMo Guardrails, Guardrails AI, Llama Guard, Azure AI Content Safety, AWS Bedrock Guardrails",
     "Yes", "Are prompt-injection and unsafe-output guardrails implemented?"),
    ("Agentic AI", "Agent Identity & Governance", "Non-human identity, access and audit for agents",
     "Microsoft Entra Agent ID, Okta for AI Agents, AWS IAM Roles for agents, CyberArk",
     "Recommended", "Are non-human identities and access controls defined for agents?"),
    ("Agentic AI", "AI FinOps", "Token usage, cost-per-action and AI spend analytics",
     "Helicone, LangSmith cost tracking, CloudZero, Vantage, internal chargeback/showback",
     "Recommended", "Is AI spend tracked per use case and team?"),
]

ws = wb.active
ws.title = "SRE Toolset Matrix"
ws.sheet_properties.tabColor = NAVY

add_banner(ws, "SRE Toolset Matrix - Industry Standard Tools by Capability", 6)

headers = ["Layer", "Capability", "Purpose", "Tools",
           "Mandatory", "Assessment Question"]
style_header_row(ws, headers, row=2)

for row, values in enumerate(rows, start=3):
    for col_num, val in enumerate(values, 1):
        cell = ws.cell(row, col_num, val)
        cell.font = body_font
        cell.border = box
        cell.alignment = (center_wrap if col_num in (1, 5)
                          else left_wrap)
    ws.row_dimensions[row].height = 30

last_row = 2 + len(rows)

# Mandatory column color coding
for txt, fill, fcolor in (
    ("Yes", green_fill, WHITE),
    ("Recommended", yellow_fill, NAVY),
    ("Advanced", orange_fill, WHITE),
):
    ws.conditional_formatting.add(
        f"E3:E{last_row}",
        FormulaRule(formula=[f'E3="{txt}"'], fill=fill)
    )

# Layer banding: subtle fill on section boundaries via manual layer colors
layer_fills = {
    "Governance": "EAF0F8",
    "Delivery": "E2EFDA",
    "Platform": "FFF2CC",
    "Observability": "DDEBF7",
    "Event Mgmt": "FCE4D6",
    "Security": "F8CBAD",
    "FinOps": "E4DFEC",
    "Agentic AI": "D0CECE",
}
prev_layer = None
for row in range(3, last_row + 1):
    layer = ws.cell(row, 1).value
    if layer != prev_layer:
        for col_num in range(1, 7):
            ws.cell(row, col_num).fill = PatternFill(
                "solid", fgColor=layer_fills.get(layer, "FFFFFF"))
        prev_layer = layer

ws.auto_filter.ref = f"A2:F{last_row}"
ws.freeze_panes = "A3"

finish_sheet(
    ws,
    {"A": 14, "B": 22, "C": 34, "D": 62,
     "E": 13, "F": 52}
)

# ---------------------------------------------
# Legend sheet
# ---------------------------------------------
legend = wb.create_sheet("Legend")
legend.sheet_properties.tabColor = "7F7F7F"

add_banner(legend, "Mandatory Rating Legend", 2)

legend_rows = [
    ("Yes", "Table stakes - absence is a significant SRE gap",
     green_fill, WHITE),
    ("Recommended", "Strongly advised for mature SRE practice",
     yellow_fill, NAVY),
    ("Advanced", "Leading-edge capability; adopt when mature",
     orange_fill, WHITE),
]
style_header_row(legend, ["Rating", "Meaning"], row=2)
for i, (rating, meaning, fill, fcolor) in enumerate(legend_rows, start=3):
    for col_num, val in enumerate((rating, meaning), 1):
        c = legend.cell(i, col_num, val)
        c.fill = fill
        c.font = Font(bold=True, color=fcolor)
        c.border = box
        c.alignment = left_wrap if col_num == 2 else center_wrap
    legend.row_dimensions[i].height = 28

legend["A7"] = ("Assessment Question column maps each capability to a "
                "question in the SRE assessment workbooks. Treat 'Yes' "
                "capabilities as procurement baseline criteria.")
legend["A7"].font = Font(italic=True, color=GRAY, size=10)
legend.merge_cells("A7:B7")

for col, w in {"A": 14, "B": 60}.items():
    legend.column_dimensions[col].width = w
legend.sheet_view.showGridLines = False

wb.properties.title = "SRE Toolset Matrix"
wb.properties.creator = "Enterprise SRE Assessment Framework"

wb.save("SRE_Tool_Matrix.xlsx")
print("Workbook created successfully.")
