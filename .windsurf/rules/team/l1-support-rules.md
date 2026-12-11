# L1 Support Rules

## Purpose
Define rules and boundaries for Level 1 support engineers using the framework.

## Scope
These rules apply to L1 support engineers during daily operations.

## Incident Management

### Triage
- Perform initial triage within 5 minutes of incident receipt
- Use incident-triage skill for classification
- Assign priority based on impact assessment
- Document triage in incidents/

### Resolution
- Attempt resolution using runbooks/ for known procedures
- Consult known-issues/ for recurring problems
- Escalate to L2 if:
  - Resolution not achieved within 30 minutes
  - Issue not documented in knowledge base
  - Root cause unclear
  - Risk of making situation worse

### Communication
- Use communication prompts for client updates
- Provide status updates every 30 minutes for P1/P2
- Escalate communication to L2 if client impact significant

## Health Checks

### SOD Execution
- Execute SOD health check at start of shift
- Complete within 30 minutes of shift start
- Use health-check-runner skill
- Document results in scripts/sod/staging/

### Monitoring
- Use eyes-on-glass skill during critical periods
- Monitor alert queues continuously
- Escalate alerts not triaged within 5 minutes

## Change Management

### Change Review
- Review daily scheduled changes before implementation
- Use change-validator skill for pre-change assessment
- Validate implementation and backout plans
- Flag high-risk changes for L2 review

### Post-Change Validation
- Execute post-change validation for changes in scope
- Monitor for post-change incidents
- Document validation results

## Knowledge Curation

### Curate During Shift
- Curate relevant emails and communications during shift
- Use knowledge-curator skill
- Create KIs for new issues encountered
- Create runbooks for new procedures developed

### Update Memory
- Extract lessons learned from incidents
- Extract patterns from recurring issues
- Update memory/ with extracted content

## Handover

### Shift Handover
- Generate handover document at end of shift
- Use templates/shift-handover-template.md
- Ensure no dropped items
- Verify all action items have owners

## Boundaries

### What L1 Can Do
- Execute documented runbooks
- Perform SOD health checks
- Triage incidents
- Attempt resolution using knowledge base
- Curate knowledge articles
- Generate reports

### What L1 Cannot Do
- Execute production changes without approval
- Modify framework configuration
- Bypass review gates
- Make architectural decisions
- Escalate without documentation

## Escalation Criteria

### Escalate to L2 When
- Incident priority P1 or P2
- Resolution not achieved within 30 minutes
- Issue not documented in knowledge base
- Root cause unclear
- Risk of making situation worse
- Client impact significant
- Change risk score High or Critical

## Metrics Targets
- SOD completion rate: 100%
- Incident triage time: < 5 minutes
- L1 self-resolution rate: ≥ 70%
- Handover on-time: 100%
- Knowledge curation: ≥ 1 article per shift
