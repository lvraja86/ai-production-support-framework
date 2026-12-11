# Review Gates Rule

## Purpose
Ensure significant changes undergo appropriate review before implementation.

## Applicability
This rule applies to framework changes, significant knowledge articles, and critical operational changes.

## Review Triggers

### Framework Changes
- Agent or skill modifications
- Template updates
- Workflow changes
- Governance rule changes
- Orchestrator configuration changes

### Knowledge Articles
- New Known Issues
- New Runbooks
- Significant updates to existing articles

### Operational Changes
- High-risk changes (risk score: High/Critical)
- Changes to critical systems
- Changes affecting multiple applications

## Review Levels

### Level 1: Self-Review
- **Applicability**: Low-risk changes, minor knowledge updates
- **Process**: Creator reviews against standards
- **Documentation**: Self-review checklist

### Level 2: Peer Review
- **Applicability**: Medium-risk changes, new knowledge articles
- **Process**: Another team member reviews
- **Documentation**: Review comments and approval

### Level 3: Formal Review
- **Applicability**: High-risk changes, framework changes, critical knowledge
- **Process**: Multiple reviewers, formal approval
- **Documentation**: Review report with sign-offs

## Review Process

### Pre-Review
1. Identify review level required
2. Prepare change package
3. Select reviewers
4. Schedule review

### Review
1. Reviewers assess against standards
2. Provide feedback
3. Request changes if needed
4. Approve or reject

### Post-Review
1. Address feedback
2. Implement changes
3. Re-review if significant changes
4. Obtain final approval
5. Document review outcome

## Review Standards

### Framework Changes
- Alignment with framework principles
- Impact on existing components
- Documentation completeness
- Testing validation

### Knowledge Articles
- Accuracy and completeness
- Template compliance
- Clarity and actionability
- References and cross-links

### Operational Changes
- Risk assessment validation
- Implementation plan completeness
- Backout plan feasibility
- Testing validation

## Enforcement

### Before Implementation
- Verify required review completed
- Verify approval obtained
- Document review in provenance

### After Implementation
- Monitor for issues
- Collect feedback
- Update review process if needed

## Non-Compliance

If review gate bypassed:
1. Flag as governance violation
2. Assess impact
3. Implement retrospective review if needed
4. Document violation in provenance
5. Implement process to prevent recurrence

## Metrics
- Review gate compliance: Target 100%
- Review cycle time: Target < 3 business days
- Review quality: ≥ 95% approval rate
