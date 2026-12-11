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
- Receive alert details
- Use alert-manager skill
- Load apps/[APP]/alerts/ for patterns
- Check memory/patterns/ for false positives
- Classify as actionable/informational/noise
- Determine if incident creation needed

### 2. Incident Creation (if applicable)
- If actionable and significant, create incident
- Follow incident-management workflow
- Link alert to incident

### 3. Noise Analysis
- Analyze alert history for patterns
- Identify top noise sources by frequency
- Correlate with maintenance windows or known issues
- Recommend suppression rules

### 4. Suppression Rule Implementation
- Implement suppression rules (with human approval)
- Monitor noise ratio improvement
- Target: < 30% noise ratio

### 5. Documentation
- Document triage decisions
- Record suppression rules
- Update apps/[APP]/alerts/
- Document in provenance/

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
