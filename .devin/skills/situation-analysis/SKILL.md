---
name: situation-analysis
description: Analyze alert situations and patterns to identify systemic issues.
---

# Situation Analysis Workflow

## Purpose
Analyze alert situations and patterns to identify systemic issues.

## Trigger
- Monthly
- Recurring alert patterns detected
- On-demand situation analysis (`/situation-analysis`)

## Parameters
- **Period / app scope**: default is the trailing month, all apps; confirm if unspecified

## Workflow Steps

### 1. Situation Data Collection
- Lead with the `alert-monitoring-agent` profile
- Load alert data from `situations/` and `apps/*/alerts/`
- Collect situation reports
- Aggregate alert patterns over the period
- **Empty-state rule**: if no alert data exists for the period, report "insufficient data" — do not infer patterns from nothing

### 2. Pattern Analysis
- Spawn `alert-triage-sub-agent` and `noise-reduction-sub-agent` (parallel) to:
  - Identify recurring alert patterns
  - Analyze alert correlations and cascades
  - Distinguish noise vs signal trends

### 3. Root Cause Analysis
- Spawn `incident-analyzer` to identify root causes of alert situations:
  - System dependencies and failure chains
  - Configuration issues
  - Monitoring gaps (missing or mis-tuned alerts)

### 4. Improvement Recommendations
- Recommend alert tuning and suppression rules (feed into `alert-management` skill)
- Recommend monitoring improvements
- Recommend process changes

### 5. Report Generation
- Generate situation analysis report
- Include pattern analysis and recommendations
- Store in `situations/{YYYY-MM}-{APP}-{Description}/`

### 6. Documentation
- Update `apps/[APP]/alerts/` with identified patterns
- Invoke `provenance-recorder` skill for the audit trail

## Expected Output
- Situation analysis report
- Alert pattern documentation
- Improvement recommendations
- Provenance entry

## Success Criteria
- Alert patterns identified
- Root causes analyzed
- Recommendations provided

## Time Target
- Complete within 1 hour
