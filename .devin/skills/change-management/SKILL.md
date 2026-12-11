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

## Parameters
- **Date / app scope**: default is today, all apps; confirm if the request implies a different scope

## Workflow Steps

### 1. Change Review (Daily)
- Lead with the `change-management-agent` profile (model: opus)
- Load scheduled changes for the day
- **Empty-state rule**: if no changes are scheduled, report "no changes scheduled" and skip to documentation — do not fabricate a review
- For each change, spawn `change-analyzer-sub-agent` (parallel for independent changes):
  - Load app dependencies from `apps/[APP]/`
  - Check `change-history/` for similar changes
  - Assess risk factors and generate risk score (Low/Medium/High/Critical)
  - Review implementation plan and validate backout plan
- Check for change conflicts and assess cumulative impact
- Generate daily change review report
- **Failure rule**: if analysis of one change fails, mark it "analysis incomplete — engineer review" and continue with the rest; never drop a scheduled change silently

### 2. Pre-Change Validation
- Invoke the `change-validator` skill
- Spawn `change-validator-sub-agent` to:
  - Analyze dependencies
  - Assess risk and impact
  - Validate implementation and backout plans
- Document validation via `provenance-recorder` skill

### 3. Post-Change Validation
- Execute health checks on affected systems (use `health-check-runner` skill / `app-health-checker` subagents)
- Spawn `post-change-validator-sub-agent` to:
  - Compare against pre-change baselines
  - Monitor for post-change incidents
  - Validate expected outcomes
  - Document issues or deviations
- Update `apps/[APP]/change-history/`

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
