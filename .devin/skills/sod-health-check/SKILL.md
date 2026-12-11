---
name: sod-health-check
description: Execute Start of Day health checks for all applications at the beginning of each shift.
---

# SOD Health Check Workflow

## Purpose
Execute Start of Day health checks for all applications at the beginning of each shift.

## Trigger
- Beginning of each shift (morning, evening, night)
- On-demand when requested

## Workflow Steps

### 1. Context Loading
- Load health check configurations from apps/*/health-checks/
- Load recent incidents from incidents/
- Load recent changes from apps/*/change-history/

### 2. Health Check Execution
- Execute health checks for all applications using health-check-runner skill
- Check critical endpoints and services
- Verify monitoring system status
- Check database connectivity
- Verify network connectivity

### 3. Status Assessment
- Determine health status for each app (Healthy/Degraded/Down)
- Identify any issues or anomalies
- Assess impact of any degradations

### 4. Report Generation
- Generate SOD report using templates/sod-checklist-template.md
- Include per-application status
- List issues identified
- Provide required follow-up actions

### 5. Staging and Dashboard Update
- Stage results in scripts/sod/staging/
- Update progress/OPERATIONAL-DASHBOARD.md
- Document execution in provenance/PROVENANCE-LEDGER.md

## Expected Output
- SOD health check report
- Updated operational dashboard
- Provenance entry

## Success Criteria
- 100% of applications checked
- All issues identified and documented
- Dashboard updated
- Provenance recorded

## Time Target
- Complete within 30 minutes of shift start
