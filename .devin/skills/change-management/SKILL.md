---
name: change-management
description: Review and validate scheduled changes for the day.
---

# Change Management Workflow

## Purpose
Review and validate scheduled changes for the day.

## Trigger
- Daily scheduled change review
- Pre-change validation request
- Post-change validation

## Workflow Steps

### 1. Change Review (Daily)
- Load scheduled changes for the day
- For each change:
  - Load app dependencies from apps/[APP]/
  - Check change-history/ for similar changes
  - Assess risk factors
  - Generate risk score (Low/Medium/High/Critical)
  - Review implementation plan
  - Validate backout plan
- Check for change conflicts
- Assess cumulative impact
- Generate daily change review report

### 2. Pre-Change Validation
- Use change-validator skill
- Analyze dependencies
- Assess risk and impact
- Validate implementation and backout plans
- Document validation in provenance/

### 3. Post-Change Validation
- Execute health checks on affected systems
- Compare against pre-change baselines
- Monitor for post-change incidents
- Validate expected outcomes
- Document any issues or deviations
- Update change-history/

## Expected Output
- Daily change review report
- Pre-change validation reports
- Post-change validation reports
- Updated change-history/
- Provenance entries

## Success Criteria
- Change success rate ≥ 95%
- Post-change incidents ≤ 2%
- All changes documented

## Time Targets
- Daily review: Before first change
- Pre-change validation: Before implementation
- Post-change validation: Within 1 hour after change
