# L2 Support Rules

## Purpose
Define rules and responsibilities for Level 2 support engineers using the framework.

## Scope
These rules apply to L2 support engineers for complex incident resolution and change management.

## Incident Management

### Escalation Handling
- Accept escalations from L1 within 15 minutes
- Review escalation package
- Assess situation and determine approach
- Communicate ETA to L1 and stakeholders

### Complex Resolution
- Perform deep investigation using log-analysis skill
- Consult memory/troubleshooting/ for complex issues
- Coordinate with vendors if applicable
- Develop resolution approach

### Root Cause Analysis
- Conduct thorough root cause analysis
- Use root-cause-analysis prompt
- Document root cause in incidents/
- Create KI if new issue

### Communication
- Provide regular updates to L1 and stakeholders
- Use communication prompts for professional updates
- Escalate to L3 if:
  - Resolution requires vendor involvement
  - Issue affects multiple applications
  - Root cause at architectural level

## Change Management

### High-Risk Changes
- Review and approve high-risk changes
- Perform detailed risk assessment
- Validate implementation and backout plans
- Execute or oversee change execution

### Change Validation
- Perform pre-change validation for complex changes
- Execute post-change validation
- Monitor for post-change incidents
- Document outcomes in change-history/

### Framework Changes
- Review proposed framework changes
- Use framework-change-analyzer skill
- Assess impact on operations
- Approve or reject based on analysis

## Knowledge Management

### Advanced Curation
- Curate complex knowledge articles
- Review and approve L1-curated articles
- Create advanced runbooks for complex procedures
- Update memory/ with strategic decisions

### Quality Assurance
- Review knowledge article quality
- Verify accuracy and completeness
- Ensure template compliance
- Provide feedback to L1

## Framework Governance

### Review Participation
- Participate in formal reviews for framework changes
- Participate in peer reviews for knowledge articles
- Provide operational perspective
- Approve or reject based on operational impact

### Provenance Verification
- Verify provenance coverage weekly
- Flag gaps for remediation
- Ensure compliance with governance rules

## Mentorship

### L1 Support
- Mentor L1 engineers on framework usage
- Provide guidance on complex incidents
- Review L1-curated knowledge articles
- Share lessons learned

### Training
- Conduct training sessions on framework features
- Update training materials as framework evolves
- Onboard new L1 engineers

## Boundaries

### What L2 Can Do
- Execute complex resolutions
- Approve high-risk changes
- Modify framework with governance approval
- Make operational decisions
- Coordinate vendor escalations
- Review and approve knowledge articles

### What L2 Cannot Do
- Modify governance rules without approval
- Bypass formal review gates
- Make architectural decisions without L3
- Approve framework changes without governance review

## Escalation Criteria

### Escalate to L3 When
- Issue requires architectural decision
- Vendor escalation at highest level needed
- Framework change requires governance approval
- Issue affects multiple teams or organizations
- Root cause at system architecture level

## Metrics Targets
- Escalation acceptance time: < 15 minutes
- Complex resolution MTTR: ≤ 6 hours
- Change success rate: ≥ 95%
- Knowledge article review: < 2 business days
- L1 mentorship: Monthly sessions
