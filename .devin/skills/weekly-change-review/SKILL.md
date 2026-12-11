---
name: weekly-change-review
description: Review all changes from the past week and analyze trends.
---

# Weekly Change Review Workflow

## Purpose
Review all changes from the past week and analyze trends.

## Trigger
- Weekly (end of week)
- On-demand change analysis (`/weekly-change-review`)

## Parameters
- **Week**: default is the current week-to-date; confirm if unspecified

## Workflow Steps

### 1. Change Data Collection
- Lead with the `change-management-agent` profile
- Load change data from `apps/*/change-history/`
- Collect all changes from the past week
- Aggregate change metrics
- **Empty-state rule**: if no changes exist for the week, report a zero-change week — do not fabricate volume or trends

### 2. Change Analysis
- Invoke the `change-validator` skill for assessment criteria
- Spawn `change-analyzer-sub-agent` (parallel per app where volume warrants):
  - Analyze change patterns over the week
  - Calculate success rates
  - Analyze failure causes
  - Track risk trends
  - Identify patterns or correlations

### 3. Trend Identification
- Spawn `trend-reporter` to identify:
  - Increasing or decreasing change volume
  - Success rate trends
  - High-risk change patterns
  - Systemic issues

### 4. Report Generation
- Generate weekly change review report
- Include change volume and trends, success rate analysis, failure patterns, recommendations
- Store in `reports/change-management/{YYYY-MM-DD}-weekly-change-review.md`

### 5. Documentation
- Spawn `dashboard-sub-agent` to update `progress/OPERATIONAL-DASHBOARD.md`
- Invoke `provenance-recorder` skill for the audit trail

## Expected Output
- Weekly change review report
- Trend analysis
- Recommendations
- Provenance entry

## Success Criteria
- All changes from week analyzed
- Trends identified
- Recommendations provided

## Time Target
- Complete within 1 hour
