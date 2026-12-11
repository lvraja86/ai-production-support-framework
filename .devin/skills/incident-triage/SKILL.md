---
name: incident-triage
description: Performs initial incident triage, classification, and priority assignment.
---

# Incident Triage Skill

## Purpose
Performs initial incident triage, classification, and priority assignment.

## When to Use
- New incident reported
- Incident symptoms provided
- Alert escalation to incident

## Capabilities
- Symptom analysis
- Impact assessment
- Priority classification (P1-P4)
- Initial diagnosis
- Escalation recommendation

## Workflow
1. Receive incident details (app, symptoms, timeline)
2. Load app context from apps/[APP]/
3. Check known-issues/ for recurring problems
4. Check memory/troubleshooting/ for similar issues
5. Check recent changes in change-history/
6. Assess impact scope and severity
7. Assign priority (P1-P4)
8. Provide initial diagnosis
9. Determine escalation need
10. Generate triage report

## Model Selection
- Use cloud SWE-1.6 for incident triage (Tier 2 task)
- Incident analysis requires moderate reasoning and cross-system context
- Production impact requires higher accuracy from cloud model
- Only use local model for simple documentation tasks post-triage

## Output
Structured triage report with priority, impact, diagnosis, and recommendations.

## Dependencies
- apps/[APP]/known-issues/
- memory/troubleshooting/
- apps/[APP]/change-history/
