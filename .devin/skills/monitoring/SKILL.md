---
name: monitoring
description: Provide continuous monitoring and surveillance during the shift.
---

# Monitoring Workflow

## Purpose
Provide continuous monitoring and surveillance during the shift.

## Trigger
- Continuous during shift
- Critical periods (changes, incidents)
- Peak business hours

## Workflow Steps

### 1. Status Monitoring
- Load current operational status from `progress/OPERATIONAL-DASHBOARD.md`
- Monitor active alerts and incidents
- Track ongoing changes
- Watch for anomalies or degradations

### 2. Alert Surveillance
- Invoke the `eyes-on-glass` skill during critical periods
- Invoke the `alert-manager` skill for alert queue checks
- Spawn `alert-triage-sub-agent` for incoming alert classification
- Spawn `noise-reduction-sub-agent` when alert volume spikes
- Proactively detect issues and escalate via `incident-management` skill if warranted

### 3. Status Communication
- Provide status updates on request
- Escalate issues rapidly if detected
- Maintain situational awareness

### 4. Dashboard Updates
- Invoke the `progress-tracker` skill
- Spawn `dashboard-sub-agent` to update `progress/OPERATIONAL-DASHBOARD.md` with current status and key metrics
- **Failure rule**: if a dashboard update fails, log it and retry next cycle — never let a reporting failure interrupt surveillance

### 5. Documentation
- Document monitoring activities and issues detected
- **Empty-state rule**: if no alerts/incients/changes are active, still record a "quiet period" entry — absence of activity is information, not a skipped step
- Invoke `provenance-recorder` skill for the audit trail

## Expected Output
- Real-time situational awareness
- Updated operational dashboard
- Proactive issue detection
- Provenance entries

## Success Criteria
- Issues detected proactively
- Rapid escalation when needed
- Dashboard current and accurate

## Time Target
- Continuous during shift
