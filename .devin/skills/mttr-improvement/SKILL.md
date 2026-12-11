---
name: mttr-improvement
description: Analyze MTTR trends and identify improvement opportunities.
---

# MTTR Improvement Workflow

## Purpose
Analyze MTTR trends and identify improvement opportunities.

## Trigger
- Monthly (following `/incident-analysis`)
- On-demand MTTR analysis (`/mttr-improvement`)

## Parameters
- **Period**: default is the latest completed month; confirm if unspecified

## Workflow Steps

### 1. MTTR Data Collection
- Lead with the `reporting-agent` profile
- Load MTTR data from the latest incident analysis in `reports/incident-analysis/`
- Collect historical MTTR data
- Aggregate by priority and application
- **Empty-state rule**: if no MTTR data exists, report "insufficient data" and recommend running `/incident-analysis` first — do not estimate MTTR

### 2. Trend Analysis
- Spawn `mttr-calculator` sub-agent to:
  - Analyze MTTR trends over time
  - Identify improving or degrading trends
  - Compare against targets (≤ 7 hours)

### 3. Root Cause Analysis
- Spawn `incident-analyzer` to identify factors contributing to high MTTR:
  - By incident type and application
  - Bottlenecks in the resolution process
  - Escalation delays vs investigation delays

### 4. Improvement Opportunity Identification
- Identify process changes, knowledge base additions, and automation opportunities
- Cross-reference `memory/lessons/` for recurring resolution gaps
- Recommend concrete actions with owners

### 5. Report Generation
- Generate MTTR improvement report using `templates/mttr-report-template.md`
- Include MTTR trends, root cause analysis, and improvement recommendations
- Store in `reports/incident-analysis/`

### 6. Documentation
- Invoke `provenance-recorder` skill for the audit trail

## Expected Output
- MTTR improvement report
- Trend analysis
- Root cause analysis
- Improvement recommendations
- Provenance entry

## Success Criteria
- MTTR ≤ 7 hours
- ≤ 5% MoM reduction
- Improvement plan defined

## Time Target
- Complete within 1 hour
