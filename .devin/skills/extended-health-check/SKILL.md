---
name: extended-health-check
description: Execute extended Start of Week health checks with comprehensive infrastructure verification.
---

# Extended Health Check Workflow (SOW)

## Purpose
Execute extended Start of Week health checks with comprehensive infrastructure verification.

## Trigger
- Weekly (Sunday or start of week)
- On-demand extended health check (`/extended-health-check`)

## Parameters
- **Week / date scope**: default is the current week; confirm if unspecified

## Workflow Steps

### 1. SOD Execution
- Lead with the `health-check-agent` profile
- Invoke the `sod-health-check` skill first — reuse its results as the baseline for extended checks
- **Failure rule**: if SOD partially fails, continue extended checks anyway and carry the failures into the SOW report

### 2. Extended Infrastructure Verification
- Spawn `app-health-checker` subagents (parallel across apps) to verify:
  - Server health across all infrastructure
  - Disk space and memory utilization
  - Network connectivity and latency
  - Load balancer status
  - Firewall and security configurations

### 3. Certificate Expiry Analysis
- Check all SSL/TLS certificates
- Spawn `trend-reporter` to generate the 30/60/90 day expiry outlook
- Flag certificates expiring soon and recommend renewal actions

### 4. Performance Baseline Comparison
- Compare current performance against baselines in `apps/*/health-checks/`
- Identify performance degradations and response time trends
- Check throughput metrics

### 5. Capacity Review
- Review current capacity utilization and trends
- Identify capacity constraints
- Recommend capacity planning actions

### 6. Dependency Health Check
- Spawn `app-status-collector` subagents to verify:
  - Upstream system availability
  - Downstream system connectivity
  - Third-party service status
- Validate dependency health per `apps/[APP]/README.md` dependency maps

### 7. Report Generation
- Generate comprehensive SOW report using `templates/sow-checklist-template.md`
- Include all SOD results plus extended checks
- Provide recommendations for any issues

### 8. Documentation
- Update `progress/OPERATIONAL-DASHBOARD.md` (via `progress-tracker` skill / `dashboard-sub-agent`)
- Invoke `provenance-recorder` skill for the audit trail

## Expected Output
- Comprehensive SOW health check report
- Certificate expiry outlook
- Performance and capacity analysis
- Updated dashboard
- Provenance entry

## Success Criteria
- All extended checks completed
- Certificate expiry outlook generated
- Performance and capacity analyzed
- All issues documented

## Time Target
- Complete within 1 hour
