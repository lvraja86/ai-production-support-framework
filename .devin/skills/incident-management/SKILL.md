---
name: incident-management
description: Manage incident lifecycle from detection through resolution.
---

# Incident Management Workflow

## Purpose
Manage incident lifecycle from detection through resolution.

## Trigger
- New incident reported
- Alert escalation to incident
- Incident status update

## Parameters
- **App / incident ID / symptoms**: required for triage; if ambiguous, ask before starting

## Workflow Steps

### 1. Incident Receipt
- Receive incident notification
- Record timestamp and source
- Create incident record in `incidents/` using the `INC-{YYYYMMDD}-{APP}-{Description}.md` naming convention

### 2. Initial Triage
- Lead with the `incident-commander-agent` profile (model: opus)
- Invoke the `incident-triage` skill for classification
- Spawn `triage-sub-agent` for the detailed assessment:
  - Load app context from `apps/[APP]/`
  - Check `known-issues/` for recurring problems
  - Check `memory/troubleshooting/` for similar issues
  - Assign priority (P1-P4) and assess impact
- **Failure rule**: if triage cannot reach a confident classification, assign provisional priority and flag for engineer review — never leave an incident unclassified silently

### 3. Investigation
- Invoke the `log-analysis` skill if logs are available
- Spawn `log-analysis-sub-agent` for log correlation
- Spawn `incident-analyzer` for cross-incident pattern context
- Check recent changes in `apps/[APP]/change-history/`
- Consult `apps/[APP]/runbooks/` for resolution procedures
- Gather relevant metrics and data

### 4. Resolution
- Spawn `resolution-sub-agent` for resolution guidance
- Execute resolution steps (human-led for production changes)
- Validate resolution
- Document root cause

### 5. Escalation (if needed)
- Invoke the `escalation-manager` skill
- Spawn `escalation-sub-agent` to prepare the escalation package
- Spawn `comms-sub-agent` to draft L2/L3 communication
- Document escalation

### 6. Closure
- Verify resolution
- If a new issue: invoke `knowledge-curator` skill to create a KI
- Invoke `memory-extractor` skill to extract lessons into `memory/lessons/`
- Invoke `provenance-recorder` skill for the audit trail

## Expected Output
- Incident record with timeline
- Resolution documentation
- Knowledge base updates (if applicable)
- Memory updates (lessons learned)
- Provenance entry

## Success Criteria
- MTTR ≤ 7 hours
- Complete documentation
- Knowledge base updated for new issues

## Time Targets
- Initial triage: < 5 minutes
- P1 escalation: < 15 minutes
- Resolution: As per priority SLA
