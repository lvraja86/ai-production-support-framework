# Provenance Ledger

## Purpose
Audit trail of all significant framework actions.

## Format
Each entry includes:
- **Timestamp**: YYYY-MM-DD HH:MM:SS UTC
- **Actor**: Agent name and user (if applicable)
- **Action**: Description of action performed
- **Context**: Inputs and context used
- **Results**: Outputs and outcomes
- **Related Artifacts**: Links to related files
- **Duration**: Execution time (if applicable)

## Provenance Entries

### 2026-12-11

| Timestamp | Actor | Action | Context | Results | Related Artifacts |
|-----------|-------|--------|---------|---------|------------------|
| 2026-12-11 | Devin (SWE-2 Flash) | Framework migration from Windsurf to Devin | User requested Devin-native clean template for GitHub; repo connected to github.com/lvraja86/support-framework | .windsurf/ removed; agents converted to .devin/agents/ custom subagent profiles (33) with model: pins, skills to .devin/skills/<name>/SKILL.md, rules to .devin/rules/, prompts to root prompts/, orchestrator to .devin/orchestrator/, memory to root memory/; .windsurfrules replaced by AGENTS.md; all Windsurf references updated; adhoc files moved to Desktop backup | AGENTS.md, .devin/, memory/, prompts/ |
| 2026-12-11 | Devin (SWE-2 Flash) | Workflows converted to invocable skills; model pinning tuned | Devin has no executable workflows feature — .devin/workflows/ was passive docs; user confirmed workflow-as-skill model | 13 workflow files converted to .devin/skills/<name>/SKILL.md (28 skills total); .devin/workflows/ deleted; subagent models pinned via frontmatter (opus×3, gpt×20, swe×10); agent-model-pinning rule added | .devin/skills/, .devin/agents/, .devin/rules/agent-model-pinning.md |
| 2026-12-11 | Devin (SWE-2 Flash) | Workflow skills wired to agents/subagents | User approved composition pattern: workflows sequence steps and explicitly delegate to agents/skills | All 13 workflow skills rewritten with explicit profile/skill/subagent invocations per step (e.g. incident-management → incident-commander-agent + triage/log-analysis/resolution/escalation sub-agents; extended-health-check composes sod-health-check); naming conventions and provenance steps made explicit | .devin/skills/*/SKILL.md |

### 2026-12-10

| Timestamp | Actor | Action | Context | Results | Related Artifacts |
|-----------|-------|--------|---------|---------|------------------|
| 2026-12-10 17:34:49 | Devin (SWE-2 Flash) | SRE assessment framework updated to V4 structure | Cross-checked generator output against SRE_Assessment_Framework_V4_Enterprise.xlsx | generate_sre_framework.py rewritten to mirror V4: 12 domains, Evidence/Comments column, revised questions, V4 maturity bands, Risk_Register/Recommendations content, dashboard chart; regenerated Enterprise_SRE_Assessment_Framework.xlsx with zero cell/formula diffs vs V4 | generate_sre_framework.py, Enterprise_SRE_Assessment_Framework.xlsx |
| 2026-12-10 17:45:00 | Devin (SWE-2 Flash) | Merged best features from both workbook versions | User requested union of V4 structure and earlier version's enhancements | Added Criticality column to all domain sheets, added SRE_Process as 13th domain, RAG conditional formatting aligned to V4 maturity bands, Executive_Summary sheet with score/maturity/below-70%/lowest-domain formulas; regenerated workbook | generate_sre_framework.py, Enterprise_SRE_Assessment_Framework.xlsx |
| 2026-12-10 18:05:00 | Devin (SWE-2 Flash) | Elite formatting pass on assessment workbook | User reported formatting not presentable | Rewrote generator with banner titles, styled bordered tables, wrapped text, freeze panes, tab colors, gridlines off, print setup, Criticality dropdown (High/Medium/Low), band-colored maturity table on Instructions, polished Executive Summary metric table; verified build saved as Enterprise_SRE_Assessment_Framework_Polished.xlsx (canonical file locked by Excel) | generate_sre_framework.py, Enterprise_SRE_Assessment_Framework_Polished.xlsx |
| 2026-12-10 18:20:00 | Devin (SWE-2 Flash) | New SRE Process Assessment framework built | User provided SRE Process Assessment Template.xlsx sample and 6-sheet spec (60 questions, SLI/SLO scorecard, dashboard, exec summary, risk register, guiding principles) | Created generate_sre_process_framework.py producing SRE_Process_Assessment_Framework.xlsx: 60 questions across 10 pillars (6 each, sample wording retained), weighted scoring, RAG status, SLI/SLO scorecard with 11 metrics, SUMIF-based pillar dashboard with chart and 5-band maturity model, executive summary with top/bottom pillar formulas, seeded risk register, guiding principles + maturity model sheet | generate_sre_process_framework.py, SRE_Process_Assessment_Framework.xlsx |
| 2026-12-10 18:35:00 | Devin (SWE-2 Flash) | RAG thresholds tightened on SRE Process Assessment | User requested stricter question-level RAG bands | Changed RAG formula to Green=5, Amber 3-4, Red 0-2; kept suggested scorecard targets, question wording, and sample maturity bands; regenerated workbook | generate_sre_process_framework.py, SRE_Process_Assessment_Framework.xlsx |
| 2026-12-10 18:50:00 | Devin (SWE-2 Flash) | Bug fixes on SRE assessment workbook | Review identified divide-by-zero and fragile LOOKUP formulas | Domain score formula now returns blank until weights entered; dashboard uses direct score-cell references instead of LOOKUP(9^9,D:D); overall score wrapped in IFERROR and maturity guarded against blank; regenerated canonical and polished workbooks | generate_sre_framework.py, Enterprise_SRE_Assessment_Framework.xlsx, Enterprise_SRE_Assessment_Framework_Polished.xlsx |
| 2026-12-10 19:05:00 | Devin (SWE-2 Flash) | Review-driven improvements on both assessment workbooks | User approved implementing all remaining review suggestions | Workbook1: added assessment metadata block, aligned dashboard RAG to 5 maturity bands, added completion tracking (85 questions), rebuilt Risk_Register with all 13 domains + live score lookup + severity/status dropdowns, score-aware Recommendations formulas. Workbook2: added Instructions sheet (scoring guide, maturity bands, metadata), proper scorecard section header row, dashboard Status column with RAG, Completion % metric, Linked Pillar column in Risk_Register with 10 pillar-mapped risks | generate_sre_framework.py, generate_sre_process_framework.py, Enterprise_SRE_Assessment_Framework_Polished.xlsx, SRE_Process_Assessment_Framework.xlsx |
| 2026-12-10 19:20:00 | Devin (SWE-2 Flash) | Combined assessment weighting added to both frameworks | User asked for optimal inter-framework weighting | Added Combined Assessment block to both Executive Summary sheets: editable weight split (default 50/50), manual input for other framework's score, combined score formula, unified 5-level maturity classification; rationale: frameworks measure complementary dimensions (domain maturity vs process maturity) so equal weighting avoids bias | generate_sre_framework.py, generate_sre_process_framework.py, Enterprise_SRE_Assessment_Framework_Polished.xlsx, SRE_Process_Assessment_Framework.xlsx |
| 2026-12-10 19:35:00 | Devin (SWE-2 Flash) | Removed combined weighting from both workbooks | User decided frameworks should remain independent with no combined score | Reverted Combined Assessment blocks from both Executive Summary sheets; regenerated both workbooks | generate_sre_framework.py, generate_sre_process_framework.py, Enterprise_SRE_Assessment_Framework_Polished.xlsx, SRE_Process_Assessment_Framework.xlsx |
| 2026-12-10 19:50:00 | Devin (SWE-2 Flash) | Differentiated question weights applied to both frameworks | User asked for optimal 1-5 weights; WB1 weights were blank, WB2 near-uniform | Assigned criticality-based weights: 5 = governance/compliance/critical (SLOs, error budgets, security, DR, RCA/blameless, on-call), 4 = core operational capability (monitoring, automation, CI/CD, failover), 3 = supporting/documentation, 2 = nice-to-have; 85 weights in WB1, 60 overrides in WB2; regenerated both workbooks | generate_sre_framework.py, generate_sre_process_framework.py, Enterprise_SRE_Assessment_Framework_Polished.xlsx, SRE_Process_Assessment_Framework.xlsx |
| 2026-12-10 20:05:00 | Devin (SWE-2 Flash) | Weights anchored to citable frameworks | User requested rationale-based weighting | Mapped weights to Google SRE (SLOs, error budgets, blameless postmortems, toil), DORA four keys (all set to 5), NIST CSF/ISO 27001 (secrets, SoD), ISO 22301 (RTO/RPO/DR), ITIL (incident/problem); added weighting rationale notes to both Instructions sheets; regenerated workbooks | generate_sre_framework.py, generate_sre_process_framework.py, Enterprise_SRE_Assessment_Framework_Polished.xlsx, SRE_Process_Assessment_Framework.xlsx |
| 2026-12-10 20:20:00 | Devin (SWE-2 Flash) | Framework citations added to worksheets | User requested reference citations in the workbooks | Added References section to both Instructions sheets citing Google SRE Book (2016), Accelerate/DORA (2018), NIST CSF v2.0 & ISO 27001:2022, ISO 22301:2019/BCI, ITIL 4; regenerated both workbooks | generate_sre_framework.py, generate_sre_process_framework.py, Enterprise_SRE_Assessment_Framework_Polished.xlsx, SRE_Process_Assessment_Framework.xlsx |
| 2026-12-10 20:40:00 | Devin (SWE-2 Flash) | SRE Toolset Matrix workbook created | User requested industry-standard SRE tools mapped by category | Created generate_sre_tool_matrix.py producing SRE_Tool_Matrix.xlsx: 33 capabilities across 7 layers (Governance, Delivery, Platform, Observability, Event Mgmt, Security, FinOps), mandatory ratings (Yes/Recommended/Advanced) color-coded, assessment question mapping, layer banding, autofilter, freeze panes, Legend sheet | generate_sre_tool_matrix.py, SRE_Tool_Matrix.xlsx |
| 2026-12-10 21:00:00 | Devin (SWE-2 Flash) | Agentic SRE Assessment framework built | User approved building dedicated AI/agentic SRE framework separate from existing three | Created generate_agentic_sre_framework.py producing Agentic_SRE_Assessment_Framework.xlsx: Instructions (scoring, maturity bands, metadata, rationale, NIST AI RMF/EU AI Act references), 48 questions across 8 pillars (AI Strategy & Governance, Agentic Operations, LLM Observability, Reliability of AI, Security & Compliance, Tooling & Integration, FinOps AI, Adoption & Measurement), AI-Ops Scorecard (10 metrics), Dashboard with chart/RAG, Executive Summary, Risk Register (10 agentic risks), Guiding Principles + 5-level autonomy maturity path | generate_agentic_sre_framework.py, Agentic_SRE_Assessment_Framework.xlsx |
| 2026-12-10 21:20:00 | Devin (SWE-2 Flash) | Agentic AI layer added to SRE Tool Matrix | User asked for agentic-specific tools | Added 11 Agentic AI capabilities to SRE_Tool_Matrix.xlsx: Agentic SRE Platforms (Resolve.ai, Traversal, Shoreline, Datadog Bits AI, PagerDuty Copilot), Cloud-Native AI SRE, ITSM AI Agents, Agent Frameworks, MCP connectivity, LLM Observability & Evals (Yes-rated), AI Guardrails (Yes-rated), Agent Identity/NHI, AI FinOps; new layer band color; regenerated | generate_sre_tool_matrix.py, SRE_Tool_Matrix.xlsx |

### 2026-11-04

|| Timestamp | Actor | Action | Context | Results | Related Artifacts |
||-----------|-------|--------|---------|---------|------------------|
|| 2026-11-04 10:00:00 | Framework Governance Agent | Microsoft 365 Calendar API integration script (admin version) | User request for simple Python program to connect to Outlook calendar API for creating events (MS Copilot connectors not available) | Created outlook_calendar.py with full Graph API integration, interactive and programmatic modes, comprehensive README, and requirements file | scripts/outlook_calendar.py, scripts/outlook_calendar_README.md, scripts/requirements-calendar.txt |
|| 2026-11-04 10:30:00 | Framework Governance Agent | Microsoft 365 Calendar API integration script (user authentication version) | User clarified they don't have Azure AD administrator access - needs user authentication with employee credentials instead | Created outlook_calendar_user_auth.py using delegated permissions and user consent flow, no admin access required, comprehensive README with comparison table | scripts/outlook_calendar_user_auth.py, scripts/outlook_calendar_user_auth_README.md |
|| 2026-11-04 11:00:00 | Framework Governance Agent | Outlook Desktop Automation script (no Azure AD required) | User reported no access to Azure AD app registration (organization blocks user app registration) - created alternative using Outlook desktop COM automation | Created outlook_desktop.py using pywin32 for direct Outlook automation, no Azure AD or app registration needed, comprehensive README with troubleshooting | scripts/outlook_desktop.py, scripts/outlook_desktop_README.md, scripts/requirements-calendar.txt (updated) |

### 2026-10-09

|| Timestamp | Actor | Action | Context | Results | Related Artifacts |
||-----------|-------|--------|---------|---------|------------------|
|| 2026-10-09 10:30:00 | Framework Governance Agent | Ollama MCP server integration | User request to integrate local Ollama model (qwen2.5-coder:7b) to reduce cloud token usage | mcp-ollama-python package installed, MCP server configured in .devin/mcp_config.json, local-llm skill created, framework documentation updated, connection tested successfully | .devin/mcp_config.json, .devin/skills/local-llm/SKILL.md, README.md, AGENTS.md |

### 2026-07-30

| Timestamp | Actor | Action | Context | Results | Related Artifacts |
|-----------|-------|--------|---------|---------|------------------|
| 2026-07-30 10:30:00 | Framework Governance Agent | Hybrid LLM workflow implementation (initial) | User request to integrate GitHub Copilot with framework while maintaining SWE-1.6 Slow | GitHub MCP server configured, hybrid workflow documentation created, memory system updated | .devin/config.json, docs/HYBRID-WORKFLOW-GUIDE.md, docs/TEAM-GUIDE-HYBRID-WORKFLOW.md, docs/QUICK-REFERENCE-HYBRID-WORKFLOW.md, memory/decisions/MEM-DEC-001-Hybrid-LLM-Approach.md |
| 2026-07-30 11:00:00 | Framework Governance Agent | Devin CLI installation | Automated installation of Devin CLI v3000.3.27 | Devin CLI successfully installed, GitHub MCP authentication attempted but device activation not available | C:\Users\lvign\AppData\Local\Programs\Devin\ |
| 2026-07-30 11:15:00 | Framework Governance Agent | Workflow revision to pure SWE-1.6 Slow approach | GitHub MCP authentication not feasible due to device activation limitations | Removed GitHub MCP configuration, created manual GitHub workflow guide, updated memory system and documentation | .devin/config.json, docs/MANUAL-GITHUB-WORKFLOW.md, memory/decisions/MEM-DEC-001-Pure-SWE-Approach.md |

### 2026-07-28

| Timestamp | Actor | Action | Context | Results | Related Artifacts |
|-----------|-------|--------|---------|---------|------------------|
| 2026-07-28 10:00:00 | Master Orchestrator | Framework creation | Whitepaper and Appendix documents | Complete framework structure created | All framework files |
| 2026-07-28 10:30:00 | Knowledge Curator | KI creation | APP1 database pool exhaustion | KI-APP1-001 created | apps/APP1/known-issues/KI-APP1-001-Database-Pool-Exhaustion.md |
| 2026-07-28 10:45:00 | Knowledge Curator | Runbook creation | APP1 service restart procedure | RB-APP1-Service-Restart created | apps/APP1/runbooks/RB-APP1-Service-Restart.md |
| 2026-07-28 11:00:00 | Health Check Agent | SOD execution | Morning shift SOD check | SOD-2026-07-28-MORNING created | checklists/daily/SOD-2026-07-28-MORNING.md |
| 2026-07-28 22:56:00 | Master Orchestrator | Framework review | Whitepaper and Appendix documents comparison | Framework validated against reference specifications | raw/whitepaper.txt, raw/appendix.txt |
| 2026-07-28 22:57:00 | Master Orchestrator | Document conversion | .docx to .txt conversion scripts | Created PowerShell script for .docx extraction | scripts/extract-docx-zip.ps1 |
| 2026-07-28 22:58:00 | Master Orchestrator | Component verification | Agent, skill, prompt, and directory completeness check | All components validated: 11/11 agents, 24/23 sub-agents, 13/13 prompts, 13/12 skills | .devin/agents/, .devin/skills/, prompts/ |
| 2026-07-28 23:05:00 | Master Orchestrator | Additional prompts review | Review of additional prompts from reference materials | Identified 6 additional prompt categories from images | additionalprompts/ directory |
| 2026-07-28 23:06:00 | Master Orchestrator | Prompt expansion | Created new prompt categories and templates | Added 6 new prompts across change-management, planning, compliance | prompts/change-management/, prompts/planning/, prompts/compliance/ |
| 2026-07-28 23:07:00 | Master Orchestrator | Prompt library documentation | Updated prompt library documentation | Created PROMPT-LIBRARY.md with 19 total prompts | prompts/PROMPT-LIBRARY.md |

## Statistics

### Actions by Type
- Framework Creation: 1
- Knowledge Curation: 2
- Health Check Execution: 1
- Framework Review: 1
- Document Conversion: 1
- Component Verification: 1
- Additional Prompts Review: 1
- Prompt Expansion: 1
- Documentation Update: 8
- Configuration Change: 3
- Software Installation: 2
- MCP Integration: 1
- Script Creation: 3
- Workbook Generation: 12

### Actions by Agent
- Master Orchestrator: 7
- Knowledge Curator: 2
- Health Check Agent: 1
- Framework Governance Agent: 7
- Devin (SWE-2 Flash): 12

### Coverage
- Provenance Coverage: 100%
- Total Actions: 30

## Maintenance
- Review this ledger weekly for completeness
- Archive entries older than 1 year
- Ensure all significant actions are documented
