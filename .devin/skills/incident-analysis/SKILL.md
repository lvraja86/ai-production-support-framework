---
name: incident-analysis
description: Generate comprehensive monthly incident analysis with trends and recommendations.
---

# Monthly Incident Analysis Workflow

## Purpose
Generate comprehensive monthly incident analysis with trends and recommendations.

## Trigger
- Monthly (first week of month)
- On-demand incident analysis (`/incident-analysis`)

## Parameters
- **Month**: `YYYY-MM`; default is the previous complete month — confirm if unspecified

## Workflow Steps

### 1. Incident Data Collection
- Lead with the `reporting-agent` profile
- Load incident data from `incidents/`
- Collect all incidents from the month
- Aggregate incident metrics
- **Empty-state rule**: if zero incidents exist for the month, generate the report stating a zero-incident month — do not fabricate analysis

### 2. MTTR Analysis
- Spawn `mttr-calculator` sub-agent to:
  - Calculate overall MTTR and MTTR by priority (P1-P4) and application
  - Compare with previous month (MoM)
  - Identify trends

### 3. Incident Volume Analysis
- Analyze incident volume trends vs previous months
- Identify patterns or anomalies
- Analyze by application and priority

### 4. Recurring Issue Analysis
- Identify recurring issues; calculate recurring issue rate (target: ≤ 10%)
- Analyze root causes of recurrence
- Cross-check `apps/*/known-issues/` coverage
- Recommend prevention measures

### 5. P1/P2 Incident Review
- Count P1/P2 incidents (target: 0)
- Spawn `incident-analyzer` to review each P1/P2 in detail
- Identify common factors and recommend prevention

### 6. Pattern and Correlation Analysis
- Spawn `incident-analyzer` sub-agent to:
  - Identify patterns across incidents
  - Detect correlations between incidents
  - Identify systemic issues

### 7. Report Generation
- Generate monthly analysis using `templates/monthly-incident-analysis-template.md`
- Include executive summary, all analyses above, and actionable recommendations
- Store in `reports/incident-analysis/{YYYY-MM}-analysis.md`

### 8. Documentation
- Spawn `dashboard-sub-agent` to update `progress/OPERATIONAL-DASHBOARD.md`
- Invoke `provenance-recorder` skill for the audit trail

## Expected Output
- Comprehensive monthly incident analysis
- MTTR analysis, recurring issue analysis, P1/P2 review, pattern analysis
- Recommendations
- Provenance entry

## Success Criteria
- MTTR ≤ 7 hours, ≤ 5% MoM reduction
- Recurring issue rate ≤ 10%
- P1/P2 incidents = 0
- All incidents analyzed

## Time Target
- Complete within 2 hours
