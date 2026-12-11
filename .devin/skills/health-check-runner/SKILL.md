---
name: health-check-runner
description: Executes SOD and SOW health checks for all applications.
---

# Health Check Runner Skill

## Purpose
Executes SOD and SOW health checks for all applications.

## When to Use
- Start of Day (SOD) health check
- Start of Week (SOW) health check
- On-demand health verification

## Capabilities
- SOD health check execution
- SOW extended health checks
- Application health monitoring
- Infrastructure verification
- Health report generation

## Workflow
1. Load health check config from apps/*/health-checks/
2. Execute health checks for all applications
3. Check critical endpoints and services
4. Verify monitoring system status
5. Check recent changes and incidents
6. For SOW: add infrastructure, certificates, performance, capacity
7. Generate health report using local-llm skill (qwen2.5-coder:7b) for cost efficiency
8. Stage results in scripts/sod/staging/
9. Update progress/OPERATIONAL-DASHBOARD.md

## Model Selection
- Use local qwen2.5-coder:7b via local-llm skill for report generation (Tier 1 task)
- Health checks are routine, low-criticality tasks ideal for local model
- Only escalate to cloud model if complex analysis is needed

## Output
Health check report with per-application status, issues, and follow-up actions.

## Dependencies
- apps/*/health-checks/
- templates/sod-checklist-template.md or sow-checklist-template.md
- scripts/sod/staging/
