---
name: mttr-improvement
description: Analyze MTTR trends and identify improvement opportunities.
---

# MTTR Improvement Workflow

## Purpose
Analyze MTTR trends and identify improvement opportunities.

## Trigger
- Monthly (following incident analysis)
- On-demand MTTR analysis

## Workflow Steps

### 1. MTTR Data Collection
- Load MTTR data from incident analysis
- Collect historical MTTR data
- Aggregate by priority and application

### 2. Trend Analysis
- Use mttr-calculator sub-agent
- Analyze MTTR trends over time
- Identify improving or degrading trends
- Compare against targets (≤ 7 hours)

### 3. Root Cause Analysis
- Identify factors contributing to high MTTR
- Analyze by incident type
- Analyze by application
- Identify bottlenecks in resolution process

### 4. Improvement Opportunity Identification
- Identify areas for improvement
- Recommend process changes
- Recommend knowledge base additions
- Recommend automation opportunities

### 5. Report Generation
- Generate MTTR improvement report using templates/mttr-report-template.md
- Include MTTR trends
- Include root cause analysis
- Include improvement recommendations

### 6. Documentation
- Store report in reports/incident-analysis/
- Document in provenance/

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
