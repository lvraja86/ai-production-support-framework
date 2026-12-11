# Getting Started Guide

## Prerequisites
- Git repository initialized
- IDE with AI assistant (Devin, Cursor, GitHub Copilot Workspace)
- Python 3.8+ installed (for automation scripts)
- Basic understanding of markdown

## Step 1: Repository Setup

### Clone or Initialize
If starting from scratch:
```bash
git init
git add .
git commit -m "Initial commit: AI Production Support Framework"
```

If cloning from existing repository:
```bash
git clone <repository-url>
cd support-framework
```

## Step 2: Customize AI Identity

### Edit AGENTS.md
Open `AGENTS.md` and customize for your organization:
- Update organization name
- Adjust role boundaries
- Customize SLA targets
- Modify escalation paths

## Step 3: Add Your Applications

### Create Application Structure
For each application you support, create a directory under `apps/`:

```bash
mkdir -p apps/APP2/known-issues
mkdir -p apps/APP2/runbooks
mkdir -p apps/APP2/health-checks
mkdir -p apps/APP2/alerts
mkdir -p apps/APP2/change-history
mkdir -p apps/APP2/docs
```

### Create Application README
Copy `apps/APP1/README.md` template and customize:
- Application purpose and architecture
- Dependencies (upstream and downstream)
- Criticality and SLA requirements
- Contacts (internal and vendor)
- Monitoring configuration

## Step 4: Configure Health Checks

### Edit SOD Configuration
Edit `scripts/sod/sod_config.json`:
```json
{
  "applications": [
    {
      "name": "APP2",
      "checks": [
        {
          "type": "http",
          "name": "Health Endpoint",
          "target": "http://app2.example.com/health",
          "expected": "200"
        }
      ]
    }
  ]
}
```

### Test Health Check
```bash
python scripts/sod/sod_runner.py --shift MORNING
```

## Step 5: Create First Knowledge Articles

### Create Known Issues
For your top 3-5 recurring issues, create KIs:
1. Copy `templates/known-issue-template.md`
2. Save to `apps/[APP]/known-issues/KI-{APP}-{NNN}-{Title}.md`
3. Fill in symptoms, root cause, resolution

### Create Runbooks
For your most common procedures:
1. Copy `templates/runbook-template.md`
2. Save to `apps/[APP]/runbooks/RB-{APP}-{Procedure}.md`
3. Fill in step-by-step procedures

## Step 6: Run First Operational SOD

### Execute SOD
```bash
python scripts/sod/sod_runner.py --shift MORNING
```

### Review Output
- Check `scripts/sod/staging/` for generated report
- Review `checklists/daily/` for saved checklist
- Verify all checks passed

### Update Dashboard
Update `progress/OPERATIONAL-DASHBOARD.md` with current status.

## Step 7: Test AI Capabilities

### Test Incident Triage
Use your AI assistant with:
```
New incident for APP1: Application responding slowly
```

### Test Knowledge Curation
Use your AI assistant with:
```
Curate this raw file into a KB article: [paste incident notes]
```

### Test Shift Handover
Use your AI assistant with:
```
Generate my shift handover document for morning
```

## Step 8: Establish Operational Cadence

### Daily (Each Shift)
- Run SOD health check
- Monitor alerts and incidents
- Curate knowledge as needed
- Generate shift handover

### Weekly (Sunday)
- Run SOW extended health check
- Review weekly changes
- Analyze alert patterns

### Monthly (First Week)
- Generate monthly incident analysis
- Calculate MTTR trends
- Review and improve processes

## Step 9: Customize Workflows

### Adjust Workflows
Review workflow skills in `.devin/skills/` (e.g. `sod-health-check`, `shift-handover`, `incident-management`) and customize:
- Add your specific procedures
- Adjust time targets
- Customize success criteria

### Customize Templates
Review templates in `templates/` and customize:
- Add organization-specific fields
- Adjust formatting
- Add required approvals

## Step 10: Train Team

### L1 Training
- Framework overview
- SOD execution
- Incident triage process
- Knowledge curation
- Shift handover process

### L2 Training
- Complex incident resolution
- Change management
- Framework governance
- Knowledge article review

## Common First Steps

### Day 1
- Set up repository
- Customize AGENTS.md
- Add first application
- Create first KI

### Day 2
- Configure health checks
- Run first SOD
- Create first runbook
- Test AI capabilities

### Week 1
- Add all applications
- Create top 5 KIs
- Establish daily SOD cadence
- Train L1 team

### Week 2
- Create runbooks for common procedures
- Implement change management workflow
- Establish shift handover process
- Train L2 team

## Troubleshooting

### SOD Runner Fails
- Check Python version (3.8+ required)
- Verify sod_config.json syntax
- Check network connectivity to endpoints
- Review error messages in output

### AI Assistant Not Loading Rules
- Verify AGENTS.md is in repository root
- Check IDE AI assistant configuration
- Ensure file is valid markdown

### Health Checks Failing
- Verify endpoint URLs are correct
- Check network connectivity
- Verify expected status codes
- Check firewall rules

## Next Steps

After completing getting started:
1. Review the 6-week adoption sprint plan
2. Customize metrics targets for your organization
3. Integrate with your monitoring systems
4. Set up email automation for reports
5. Establish governance processes

## Support

For questions or issues:
- Review the main README.md
- Check agent and skill documentation
- Review workflow definitions
- Consult with team members
