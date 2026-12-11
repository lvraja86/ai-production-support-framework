# AI Production Support Framework

## Overview
An AI-first production support framework built on structured knowledge, automated workflows, and intelligent analysis. This framework enables production support teams to leverage AI assistants for incident management, health checks, knowledge curation, and operational excellence.

## Philosophy
Your AI assistant is only as good as the operational knowledge you give it. This framework provides the structure to organize that knowledge and the workflows to leverage AI capabilities effectively.

## Key Features
- **Knowledge-First**: Structured knowledge base for all applications
- **AI-Augmented**: Leverages IDE-based AI assistants (Devin, Cursor, GitHub Copilot Workspace)
- **Hybrid AI Powered**: Cloud LLM for complex reasoning + local Ollama model for cost-efficient tasks
- **Automated Workflows**: Daily, weekly, and monthly operational workflows
- **Provenance Tracking**: Complete audit trail of all significant actions
- **No Vendor Lock-In**: Uses markdown files and git - no proprietary tools required

## Quick Start

### Prerequisites
- Git repository
- IDE with AI assistant (Devin, Cursor, GitHub Copilot Workspace, or similar)
- Python 3.8+ (for automation scripts)

### Setup
1. Clone this repository
2. Customize `AGENTS.md` for your organization
3. Add your applications to `apps/` directory
4. Configure health checks in `scripts/sod/sod_config.json`
5. Run your first SOD health check

### First SOD Health Check
```bash
python scripts/sod/sod_runner.py --shift MORNING
```

## Framework Structure

```
support-framework/
├── AGENTS.md                          # AI identity and rules
├── .devin/                              # AI configuration
│   ├── agents/                             # Agent definitions
│   │   ├── master-orchestrator-agent.md    # Request routing
│   │   ├── health-check-agent.md            # Health checks
│   │   ├── incident-commander-agent.md     # Incident management
│   │   ├── alert-monitoring-agent.md        # Alert management
│   │   ├── change-management-agent.md      # Change management
│   │   ├── handover-agent.md               # Shift handover
│   │   ├── knowledge-curation-agent.md     # Knowledge curation
│   │   ├── reporting-agent.md              # Reports and metrics
│   │   ├── onboarding-agent.md             # App onboarding
│   │   ├── framework-governance-agent.md   # Framework governance
│   │   ├── memory-management-agent.md      # Memory system
│   │   └── ...                             # + 23 sub-agent profiles (flat .md files)
│   ├── skills/                             # 28 skills (<name>/SKILL.md)
│   │   ├── incident-triage/                # Capability skills (how)
│   │   ├── health-check-runner/
│   │   ├── ...                             # + 13 workflow skills (when/how)
│   │   └── sod-health-check/               # e.g. /sod-health-check, /shift-handover
│   ├── rules/                              # Governance rules
│   ├── orchestrator/                       # Orchestrator config
│   └── config.json / mcp_config.json       # Devin configuration
├── prompts/                                # 13 prompt templates
├── memory/                                 # Persistent memory system
├── apps/                                   # Application knowledge
│   └── [APP]/                              # Per-application structure
│       ├── README.md                       # App overview
│       ├── known-issues/                   # Known issues
│       ├── runbooks/                       # Runbooks
│       ├── health-checks/                  # Health check config
│       ├── alerts/                         # Alert patterns
│       ├── change-history/                 # Change history
│       └── docs/                           # Additional docs
├── templates/                              # Document templates
├── checklists/                             # SOD/SOW checklists
├── reports/                                # Generated reports
├── scripts/                                # Automation scripts
│   ├── sod/                                # SOD runner
│   └── health-checks/                      # Health check scripts
├── incidents/                              # Incident records
├── situations/                             # Alert situations
├── provenance/                             # Audit trail
├── progress/                               # Operational dashboard
├── witness-reviews/                        # Quality reviews
├── raw/                                    # Knowledge curation pipeline
└── docs/                                   # Documentation
```

## Core Components

### 1. AI Identity and Rules
`AGENTS.md` defines the AI assistant's identity, capabilities, and mandatory rules. This file is auto-loaded by IDE-based AI assistants.

### 2. Agent Architecture
The framework uses a hierarchical agent model:
- **Master Orchestrator**: Routes requests to appropriate agents
- **10 Primary Agents**: Specialized agents for major functions
- **23 Sub-Agents**: Focused specialists for specific tasks

### 3. AI Skills
28 invocable skills (`/skill-name`) in two categories:
- **Capability skills** (15): reusable task procedures — incident-triage, log-analysis, health-check-runner, alert-manager, knowledge-curator, escalation-manager, change-validator, eyes-on-glass, framework-change-analyzer, memory-extractor, provenance-recorder, progress-tracker, witness-reviewer, model-selector, local-llm
- **Workflow skills** (13): sequential operational workflows that compose agents and skills — sod-health-check, shift-handover, incident-management, alert-management, change-management, email-curation, monitoring, extended-health-check, weekly-change-review, incident-analysis, mttr-improvement, situation-analysis, knowledge-curation

### 4. Operational Workflows
Structured workflows for daily, weekly, and monthly operations (invocable as skills):
- **Daily**: `/sod-health-check`, `/incident-management`, `/change-management`, `/alert-management`, `/shift-handover`, `/monitoring`, `/email-curation`
- **Weekly**: `/extended-health-check`, `/weekly-change-review`
- **Monthly**: `/incident-analysis`, `/mttr-improvement`, `/situation-analysis`

### 5. Document Templates
8+ templates for consistent artifact creation:
- Known Issue template
- Runbook template
- Postmortem template
- Shift handover template
- SOD checklist template
- SOW checklist template
- Monthly incident analysis template
- MTTR report template

### 6. Memory System
Persistent memory for organizational knowledge:
- Decisions (architectural and operational)
- Patterns (system behavior patterns)
- Lessons (lessons learned)
- Conventions (team standards)
- Troubleshooting (guides and fixes)
- Vendor (vendor information)

### 7. Governance Rules
Rules to ensure framework quality and compliance:
- Provenance required (audit trail)
- Memory persistence (continuous learning)
- Review gates (change approval)
- L1/L2 support rules (role boundaries)

## Usage Examples

### Running SOD Health Check
```bash
python scripts/sod/sod_runner.py --shift MORNING
```

### Triage Incident
Use the prompt: "New incident for APP1: Application responding slowly"

### Create Known Issue
Use the prompt: "Curate this raw file into a KB article: [paste content]"

### Generate Shift Handover
Use the prompt: "Generate my shift handover document for morning"

### Review Changes
Use the prompt: "Review today's scheduled changes for my applications"

### Monthly Analysis
Use the prompt: "Generate the monthly incident analysis for 2026-07"

## Metrics and Targets

### Incident Management
- MTTR: ≤ 7 hours, ≤ 5% MoM reduction
- P1/P2 incidents: 0 per month
- Recurring issue rate: ≤ 10%
- L1 self-resolution rate: ≥ 70%

### Alert Management
- Acknowledgment time: < 5 minutes
- Noise ratio: < 30%
- Alert-to-incident ratio: < 10:1

### Health Checks
- SOD completion rate: 100% per shift
- Pass rate: ≥ 98%

### Change Management
- Change success rate: ≥ 95%
- Post-change incidents: ≤ 2%

### Knowledge Base
- Apps with ≥ 1 KI + 1 runbook: 100%
- New articles per month: ≥ 5

### Handover
- On-time completion: 100% per shift
- Dropped items: 0

## Maturity Model

| Level | Name | Indicators |
|-------|------|------------|
| 0 | Reactive | No structured KB; tribal knowledge only |
| 1 | Documented | KB exists but manually maintained |
| 2 | Automated | Health checks automated; templates in use |
| 3 | AI-Augmented | AI assists with triage, analysis, curation |
| 4 | Predictive | Framework surfaces trends proactively |
| 5 | Self-Improving | Every incident strengthens KB automatically |

Most teams reach Level 2 in 2 weeks and Level 3 in 6 weeks.

## 6-Week Adoption Sprint Plan

### Week 1-2: Foundation
- Repository structure + templates
- AI identity + rules
- First KB articles (top 3-5 known issues)
- Core AI skills
- SOD automation
- First operational SOD
- Shift handover workflow

### Week 3-4: Activation
- KB expansion (≥ 1 KI per app)
- Change management workflow
- Alert management (suppression rules)
- Monthly reporting (first incident analysis)
- Dashboard metrics (≥ 5 metrics)
- System integrations

### Week 5-6: Maturity
- Full KB coverage (all apps with KIs + runbooks)
- Cross-app dependency mapping
- All workflows operational
- Email automation
- Retrospective

## Common Pitfalls

| Pitfall | Why It Fails | Fix |
|---------|--------------|-----|
| Starting with tool integrations | Build plumbing before content | Start with knowledge structure first |
| Writing aspirational docs | Unused templates create false confidence | Only create what you will use this week |
| Skipping provenance | No audit trail means no accountability | Make provenance recording automatic |
| Not curating after incidents | Knowledge decays immediately | Curate within 24 hours of every incident |
| Overcomplicating automation | Complex scripts break and nobody maintains | Start with simple markdown reports |
| Single-person dependency | Framework dies when champion leaves | Ensure 2+ people run SOD workflows weekly |

## Quick Reference: Essential Prompts

| What You Want | Prompt |
|---------------|--------|
| Start SOD | "Run my start of day health check for all apps" |
| Triage incident | "New incident for [APP]: [describe symptoms]" |
| Build escalation | "I need to escalate [INC#] to L2. Build the escalation package." |
| Curate knowledge | "Curate this raw file into a KB article: [describe or paste content]" |
| Shift handover | "Generate my shift handover document for [shift]" |
| Change review | "Review today's scheduled changes for my applications" |
| Monthly analysis | "Generate the monthly incident analysis for [month]" |
| Create KI | "Create a Known Issue for [APP]: [describe the problem]" |
| Create runbook | "Create a runbook for [APP]: [describe the procedure]" |
| Dashboard update | "Update the operational dashboard with current status" |

## File Naming Conventions

### Knowledge Articles
- Known Issue: KI-{APP}-{NNN}-{Short-Title}.md
- Runbook: RB-{APP}-{Procedure-Name}.md

### Operational Artifacts
- SOD: SOD-{YYYY-MM-DD}-{SHIFT}.md
- SOW: SOW-{YYYY-MM-DD}.md
- Handover: HANDOVER-{YYYY-MM-DD}-{SHIFT}.md
- Incident: INC-{YYYYMMDD}-{APP}-{Description}.md
- Situation: SIT-{YYYY-MM}-{APP}-{Description}/
- Monthly Analysis: {YYYY-MM}-analysis.md
- Change Report: {YYYY-MM-DD}-daily-change-review.md

### Memory Entries
- Decision: MEM-DEC-{NNN}-{Short-Title}.md
- Pattern: MEM-PAT-{NNN}-{Short-Title}.md
- Lesson: MEM-LES-{NNN}-{Short-Title}.md
- Convention: MEM-CON-{NNN}-{Short-Title}.md
- Troubleshooting: MEM-TRB-{NNN}-{Short-Title}.md
- Vendor: MEM-VEN-{NNN}-{Short-Title}.md

## AI Configuration

The framework uses a hybrid AI approach for optimal cost and performance:

- **Primary LLM**: Devin's cloud model for complex reasoning, framework workflows, and analysis
- **Local LLM**: Ollama (qwen2.5-coder:7b) for cost-efficient tasks via MCP integration
- **GitHub Integration**: Git + `gh` CLI for version control and repository operations

### Local LLM Integration
The framework includes Ollama MCP server integration for local model usage:
- **Model**: qwen2.5-coder:7b (4.7 GB, 7.6B parameters, 32768 token context)
- **Purpose**: Reduce cloud token usage for code generation, text analysis, and documentation
- **When to Use**: Simple coding tasks, cost-sensitive operations, offline environments
- **When NOT to Use**: Complex multi-file refactors, tasks requiring deep reasoning
- **Configuration**: `.devin/mcp_config.json` with `mcp-ollama-python` package
- **Skill**: Use the `local-llm` skill to invoke local models
- **Agents**: Custom subagent profiles in `.devin/agents/` (master orchestrator can spawn them via `max-nesting`)

## Support and Contribution

This framework is designed to be forked and adapted. Replace the application inventory with your own, customize the SLA targets, adjust the role boundaries, and start curating knowledge.

## License

This framework is provided as-is for adaptation to your organization's needs.

## Acknowledgments

Built from operational experience supporting 20+ enterprise applications across a 24/7 production support organization. No vendor lock-in. No proprietary tools. Just structured knowledge and an AI that reads it.

## Version
- **Version**: 1.0
- **Last Updated**: 2026-07-28
