# Orchestrator Configuration

## Purpose
Configuration for the Master Orchestrator Agent to route requests to appropriate primary agents.

## Routing Rules

### Health Check Requests
**Keywords**: "SOD", "SOW", "health check", "system status", "check status"
**Route to**: Health Check Agent
**Skill**: health-check-runner

### Incident Requests
**Keywords**: "incident", "triage", "escalate", "investigate", "outage", "down"
**Route to**: Incident Commander Agent
**Skills**: incident-triage, log-analysis, escalation-manager

### Alert Requests
**Keywords**: "alert", "noise", "suppress", "alert triage"
**Route to**: Alert Monitoring Agent
**Skill**: alert-manager

### Change Requests
**Keywords**: "change", "validation", "risk", "implementation", "backout"
**Route to**: Change Management Agent
**Skill**: change-validator

### Handover Requests
**Keywords**: "handover", "shift", "transition"
**Route to**: Handover Agent

### Knowledge Requests
**Keywords**: "curate", "KI", "known issue", "runbook", "knowledge"
**Route to**: Knowledge Curator Agent
**Skill**: knowledge-curator

### Reporting Requests
**Keywords**: "report", "dashboard", "analysis", "metrics", "MTTR"
**Route to**: Reporting Agent
**Skills**: progress-tracker, witness-reviewer

### Onboarding Requests
**Keywords**: "onboard", "new app", "add application"
**Route to**: Onboarding Agent

### Framework Requests
**Keywords**: "framework", "governance", "rules", "structure"
**Route to**: Framework Governance Agent
**Skill**: framework-change-analyzer

### Memory Requests
**Keywords**: "memory", "pattern", "lesson", "decision"
**Route to**: Memory Management Agent
**Skill**: memory-extractor

## Context Loading Priority

Before routing to any agent, load context in this order:
1. **Application Context**: apps/[APP]/README.md
2. **Known Issues**: apps/[APP]/known-issues/
3. **Memory Patterns**: memory/patterns/
4. **Memory Troubleshooting**: memory/troubleshooting/
5. **Recent Changes**: apps/[APP]/change-history/
6. **Recent Incidents**: incidents/

## Parallel Execution Rules

### Independent Operations (Execute in Parallel)
- SOD health checks for multiple applications
- Alert triage for multiple alerts
- Change validation for multiple changes
- Knowledge curation for multiple files

### Sequential Operations (Execute Sequentially)
- Incident triage → Investigation → Resolution
- Pre-change validation → Change execution → Post-change validation
- Knowledge curation → Memory extraction → Indexing

## Provenance Enforcement

All significant actions must trigger provenance-recorder skill:
- Incident investigations
- Change validations
- Knowledge curation
- Automation executions
- Framework changes

## Error Handling

### Ambiguous Routing
If request matches multiple routing rules:
1. Ask user for clarification
2. Suggest most likely agent
3. Wait for user confirmation

### Missing Context
If required context is missing:
1. Identify missing context
2. Request from user
3. Proceed with available context if user approves

### Agent Failure
If agent fails to execute:
1. Log error
2. Provide fallback or manual procedure
3. Escalate to human engineer
4. Document in provenance

## Agent Capabilities Reference

| Agent | Primary Skills | Sub-Agents |
|-------|----------------|------------|
| Health Check | health-check-runner | app-health-checker, app-status-collector, dashboard |
| Incident Commander | incident-triage, log-analysis, escalation-manager | triage, log-analysis, escalation, resolution, comms |
| Alert Monitoring | alert-manager | alert-triage, noise-reduction, dashboard |
| Change Management | change-validator | change-validator, post-change-validator, change-analyzer |
| Handover | - | dashboard, provenance |
| Knowledge Curator | knowledge-curator | raw-file-processor, article-reviewer, kb-indexer, extraction, persistence |
| Reporting | progress-tracker, witness-reviewer | incident-analyzer, mttr-calculator, trend-reporter, dashboard |
| Onboarding | - | extraction, dashboard, kb-indexer |
| Framework Governance | framework-change-analyzer | framework-change-analyzer, review, provenance, witness-reviewer |
| Memory Management | memory-extractor | extraction, persistence, kb-indexer |

## Configuration Version
- **Version**: 1.0
- **Last Updated**: 2026-07-28
- **Maintained by**: Framework Governance Agent
