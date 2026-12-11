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

## Workflow Steps

### 1. Incident Receipt
- Receive incident notification
- Record timestamp and source
- Create incident record in incidents/

### 2. Initial Triage
- Use incident-triage skill for classification
- Load app context from apps/[APP]/
- Check known-issues/ for recurring problems
- Check memory/troubleshooting/ for similar issues
- Assign priority (P1-P4)
- Assess impact

### 3. Investigation
- Use log-analysis skill if logs available
- Check recent changes in change-history/
- Consult runbooks/ for resolution procedures
- Gather relevant metrics and data

### 4. Resolution
- Provide resolution guidance using resolution-sub-agent
- Execute resolution steps (human-led)
- Validate resolution
- Document root cause

### 5. Escalation (if needed)
- Use escalation-manager skill
- Prepare escalation package
- Draft communication for L2/L3
- Document escalation

### 6. Closure
- Verify resolution
- Update knowledge base if new issue
- Extract lessons for memory/
- Document in provenance/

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
