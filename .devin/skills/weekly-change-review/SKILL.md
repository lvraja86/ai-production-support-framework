---
name: weekly-change-review
description: Review all changes from the past week and analyze trends.
---

# Weekly Change Review Workflow

## Purpose
Review all changes from the past week and analyze trends.

## Trigger
- Weekly (end of week)
- On-demand change analysis

## Workflow Steps

### 1. Change Data Collection
- Load change data from apps/*/change-history/
- Collect all changes from the past week
- Aggregate change metrics

### 2. Change Analysis
- Use change-analyzer-sub-agent
- Analyze change patterns over the week
- Calculate success rates
- Analyze failure causes
- Track risk trends
- Identify any patterns or correlations

### 3. Trend Identification
- Identify increasing or decreasing change volume
- Track success rate trends
- Identify high-risk change patterns
- Detect any systemic issues

### 4. Report Generation
- Generate weekly change review report
- Include change volume and trends
- Include success rate analysis
- Include failure patterns
- Include recommendations

### 5. Documentation
- Store report in reports/change-management/
- Update progress/OPERATIONAL-DASHBOARD.md
- Document in provenance/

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
