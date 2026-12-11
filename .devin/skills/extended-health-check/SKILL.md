---
name: extended-health-check
description: Execute extended Start of Week health checks with comprehensive infrastructure verification.
---

# Extended Health Check Workflow (SOW)

## Purpose
Execute extended Start of Week health checks with comprehensive infrastructure verification.

## Trigger
- Weekly (Sunday or start of week)
- On-demand extended health check

## Workflow Steps

### 1. SOD Execution
- Execute all SOD health checks
- Follow sod-health-check workflow

### 2. Extended Infrastructure Verification
- Verify server health across all infrastructure
- Check disk space and memory utilization
- Verify network connectivity and latency
- Check load balancer status
- Verify firewall and security configurations

### 3. Certificate Expiry Analysis
- Check all SSL/TLS certificates
- Generate 30/60/90 day expiry outlook
- Flag certificates expiring soon
- Recommend renewal actions

### 4. Performance Baseline Comparison
- Compare current performance against baselines
- Identify performance degradations
- Analyze response time trends
- Check throughput metrics

### 5. Capacity Review
- Review current capacity utilization
- Analyze capacity trends
- Identify capacity constraints
- Recommend capacity planning actions

### 6. Dependency Health Check
- Verify upstream system availability
- Verify downstream system connectivity
- Check third-party service status
- Validate dependency health

### 7. Report Generation
- Generate comprehensive SOW report using templates/sow-checklist-template.md
- Include all SOD results plus extended checks
- Provide recommendations for any issues

### 8. Documentation
- Update progress/OPERATIONAL-DASHBOARD.md
- Document in provenance/PROVENANCE-LEDGER.md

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
