---
name: sod-health-check
description: Execute Start of Day health checks for all applications at the beginning of each shift.
---

# SOD Health Check Workflow

## Purpose
Execute Start of Day health checks for all applications at the beginning of each shift.

## Trigger
- Beginning of each shift (morning, evening, night)
- On-demand when requested (`/sod-health-check`)

## Parameters
- **Shift**: MORNING / EVENING / NIGHT. If not specified by the user, ask before starting — it determines the report filename.

## Workflow Steps

### 1. Context Loading
- Enumerate applications under `apps/` (each app = one subdirectory with `health-checks/`)
- Load health check configurations from `apps/*/health-checks/`
- **Empty-state rule**: if an app has no health check configs, fall back to `scripts/sod/sod_config.json` and `scripts/health-checks/url_healthcheck.py`. If no checks exist anywhere, report "no checks configured" for that app — never mark it Healthy without running a check.
- Load recent incidents from `incidents/`
- Load recent changes from `apps/*/change-history/`

### 2. Health Check Execution
- Invoke the `health-check-runner` skill for the check methodology and report format
- For each application, spawn an `app-health-checker` subagent (run independent apps as parallel background subagents):
  - Check critical endpoints and services
  - Verify monitoring system status
  - Check database connectivity
  - Verify network connectivity
- Use `app-status-collector` subagents to gather read-only status inputs (API/script calls) that feed the health-checker checks
- Stage raw results in `scripts/sod/staging/`
- **Failure rule**: if a subagent fails or an endpoint is unreachable, mark that app Degraded/Unknown and continue with remaining apps — a failed check is a finding, not a workflow error. Only abort if context loading itself fails.

### 3. Status Assessment
- Aggregate subagent results; determine health status per app (Healthy/Degraded/Down)
- Identify issues or anomalies; assess impact of any degradations
- For ambiguous or critical findings, escalate analysis via the `health-check-agent` profile

### 4. Report Generation
- Generate the SOD report using `templates/sod-checklist-template.md`
- Include per-application status, issues identified, and required follow-up actions
- Save to `checklists/daily/SOD-{YYYY-MM-DD}-{SHIFT}.md`

### 5. Staging and Dashboard Update
- Finalize staged results in `scripts/sod/staging/`
- Update `progress/OPERATIONAL-DASHBOARD.md`
- Invoke the `provenance-recorder` skill to document execution in `provenance/PROVENANCE-LEDGER.md`

## Expected Output
- SOD health check report in `checklists/daily/`
- Staged results in `scripts/sod/staging/`
- Updated operational dashboard
- Provenance entry

## Success Criteria
- 100% of applications checked
- All issues identified and documented
- Dashboard updated
- Provenance recorded

## Time Target
- Complete within 30 minutes of shift start
