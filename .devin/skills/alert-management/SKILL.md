---
name: alert-management
description: Manage alert triage, noise reduction, and suppression rules.
---

# Alert Management Workflow

## Purpose
Manage alert triage, noise reduction, and suppression rules.

## Trigger
- Incoming alert
- Noise pattern analysis request
- Alert suppression rule creation

## Workflow Steps

### 1. Alert Triage
- Lead with the `alert-monitoring-agent` profile
- Invoke the `alert-manager` skill
- Spawn `alert-triage-sub-agent` for classification:
  - Load `apps/[APP]/alerts/` for known patterns
  - Check `memory/patterns/` for false positives
  - Classify as actionable/informational/noise
  - Determine if incident creation is needed

### 2. Incident Creation (if applicable)
- If actionable and significant, hand off to the `incident-management` skill
- Link alert to the created incident record

### 3. Noise Analysis
- Spawn `noise-reduction-sub-agent` to analyze alert history
- Identify top noise sources by frequency
- Correlate with maintenance windows or known issues
- Recommend suppression rules

### 4. Suppression Rule Implementation
- Implement suppression rules (with human approval)
- Monitor noise ratio improvement
- Target: < 30% noise ratio

### 5. Documentation
- Update `apps/[APP]/alerts/` with triage decisions and suppression rules
- Spawn `dashboard-sub-agent` to reflect alert status on the operational dashboard
- Invoke `provenance-recorder` skill for the audit trail

## Expected Output
- Alert classification
- Incident records (if created)
- Suppression rules (if implemented)
- Updated alert patterns
- Provenance entries

## Success Criteria
- Alert acknowledgment time < 5 minutes
- Noise ratio < 30%
- Alert-to-incident ratio < 10:1

## Time Targets
- Alert triage: < 5 minutes
- Noise analysis: Weekly
