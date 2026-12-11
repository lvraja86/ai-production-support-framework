# SOD Health Check Prompt

## When to Use
Use this prompt to run the Start of Day (SOD) health check for all applications.

## Prompt
```
Run my start of day health check for all applications. 

For each application in apps/:
1. Load the health check configuration from apps/[APP]/health-checks/
2. Execute the defined health checks
3. Verify critical endpoints and services
4. Check recent changes and incidents
5. Determine health status (Healthy/Degraded/Down)

Generate a comprehensive SOD report using templates/sod-checklist-template.md with:
- Overall system status
- Per-application health status
- Any issues identified
- Required follow-up actions

Stage the results in scripts/sod/staging/ and update progress/OPERATIONAL-DASHBOARD.md.
```

## Expected Output
- SOD health check report
- Per-application status
- Issues and follow-up actions
