---
name: incident-analysis
description: Generate comprehensive monthly incident analysis with trends and recommendations.
---

# Monthly Incident Analysis Workflow

## Purpose
Generate comprehensive monthly incident analysis with trends and recommendations.

## Trigger
- Monthly (first week of month)
- On-demand incident analysis

## Workflow Steps

### 1. Incident Data Collection
- Load incident data from incidents/
- Collect all incidents from the month
- Aggregate incident metrics

### 2. MTTR Analysis
- Use mttr-calculator sub-agent
- Calculate overall MTTR
- Calculate MTTR by priority (P1-P4)
- Calculate MTTR by application
- Compare with previous month (MoM)
- Identify trends

### 3. Incident Volume Analysis
- Analyze incident volume trends
- Compare with previous months
- Identify patterns or anomalies
- Analyze by application and priority

### 4. Recurring Issue Analysis
- Identify recurring issues
- Calculate recurring issue rate (target: ≤ 10%)
- Analyze root causes of recurrence
- Recommend prevention measures

### 5. P1/P2 Incident Review
- Count P1/P2 incidents (target: 0)
- Analyze each P1/P2 in detail
- Identify common factors
- Recommend prevention

### 6. Pattern and Correlation Analysis
- Use incident-analyzer sub-agent
- Identify patterns across incidents
- Detect correlations between incidents
- Identify systemic issues

### 7. Report Generation
- Generate monthly analysis using templates/monthly-incident-analysis-template.md
- Include executive summary
- Include all analyses above
- Provide actionable recommendations

### 8. Documentation
- Store report in reports/incident-analysis/
- Update progress/OPERATIONAL-DASHBOARD.md
- Document in provenance/

## Expected Output
- Comprehensive monthly incident analysis
- MTTR analysis
- Recurring issue analysis
- P1/P2 review
- Pattern analysis
- Recommendations
- Provenance entry

## Success Criteria
- MTTR ≤ 7 hours, ≤ 5% MoM reduction
- Recurring issue rate ≤ 10%
- P1/P2 incidents = 0
- All incidents analyzed

## Time Target
- Complete within 2 hours
