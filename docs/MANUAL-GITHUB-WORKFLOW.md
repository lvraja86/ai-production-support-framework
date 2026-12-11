# Manual GitHub Workflow Guide

## Overview

This guide explains how to effectively use SWE-1.6 Slow for framework operations while handling GitHub operations manually through GitHub's web interface. This approach provides the best of both worlds: AI-powered analysis with reliable manual GitHub operations.

## Architecture

### Primary LLM: SWE-1.6 Slow
- **Purpose**: All framework operations including complex reasoning, incident analysis, knowledge curation
- **Strengths**: Deep understanding of codebase, complex troubleshooting, knowledge system integration
- **Used For**: 
  - SOD/SOW health checks
  - Incident triage and investigation
  - Knowledge curation and memory extraction
  - Complex automation workflows
  - Framework-specific operations
  - GitHub analysis and recommendations

### Manual GitHub Operations
- **Purpose**: GitHub-specific operations through GitHub's web interface
- **Strengths**: Reliable, familiar, no authentication dependencies
- **Used For**:
  - Creating and managing GitHub issues
  - Analyzing pull requests
  - Searching repositories
  - GitHub-specific automation
  - Release and branch management

## Task Workflow Matrix

| Task Type | AI Role | Manual Role | Workflow |
|-----------|---------|-------------|----------|
| **SOD Health Checks** | Full execution | None | AI runs complete health check |
| **Incident Triage** | Analysis & recommendations | Create GitHub issue if needed | AI analyzes → manual creates issue |
| **Knowledge Curation** | Full execution | None | AI curates complete knowledge article |
| **Change Validation** | Analysis & risk assessment | Manual PR review | AI assesses risk → manual reviews PR |
| **GitHub Issue Creation** | Draft content | Create issue | AI drafts → manual creates |
| **PR Analysis** | Code analysis | Manual review | AI analyzes → manual reviews |
| **Repo Search** | Analysis strategies | Manual search | AI suggests approach → manual searches |
| **Release Management** | Release notes | Manual release | AI generates notes → manual creates release |

## Usage Examples

### Example 1: Incident Analysis → GitHub Issue Creation

**Step 1: AI Analysis**
```bash
# Use SWE-1.6 Slow to analyze incident
"Analyze the incident in incidents/INC-2026-07-30-001.md and provide root cause analysis with recommended fix"
```

**Step 2: Manual GitHub Issue**
Based on AI analysis, create GitHub issue manually:
1. Go to GitHub repository
2. Click "New Issue"
3. Use AI-generated title and description
4. Apply appropriate labels based on AI recommendations
5. Link to incident document in framework

### Example 2: Change Validation → Manual PR Review

**Step 1: AI Risk Assessment**
```bash
# Use SWE-1.6 Slow for change validation
"Validate the change risk for the upcoming deployment using the change-validator skill"
```

**Step 2: Manual PR Review**
Based on AI assessment:
1. Review the PR in GitHub
2. Focus on areas AI flagged as high-risk
3. Use AI's checklist for validation
4. Document approval/rejection in framework

### Example 3: Knowledge Curation with Repo Search

**Step 1: AI Analysis Strategy**
```bash
# Use SWE-1.6 Slow to determine search strategy
"Analyze what we should search for in GitHub repos regarding database timeout issues"
```

**Step 2: Manual GitHub Search**
1. Use GitHub's search with AI-recommended terms
2. Review relevant repositories and issues
3. Feed findings back to AI for curation

**Step 3: AI Curation**
```bash
# Use SWE-1.6 Slow to curate findings
"Using the GitHub search findings I provide, curate a known issue article for APP1"
```

## Framework Integration

### Updated Agent Capabilities

All framework agents continue to use SWE-1.6 Slow with enhanced manual GitHub guidance:

- **Incident Commander Agent**: Provides GitHub issue drafts and recommendations
- **Change Management Agent**: Offers PR analysis checklists and risk assessments
- **Knowledge Curator Agent**: Suggests GitHub search strategies and curates findings
- **Reporting Agent**: Provides GitHub metrics gathering guidance

### Workflow Enhancements

Enhanced workflows that include manual GitHub steps:

- **incident-triage**: Generates GitHub issue templates based on analysis
- **change-validator**: Creates PR review checklists and risk assessment guides
- **knowledge-curator**: Recommends GitHub search strategies and content analysis
- **escalation-manager**: Provides GitHub issue templates for escalations

## Best Practices

### 1. AI-to-Manual Transition
- **Clear Handoff**: AI should provide clear, actionable recommendations
- **Templates**: Use AI-generated templates for consistent manual operations
- **Documentation**: Document both AI analysis and manual actions in framework
- **Feedback Loop**: Feed manual GitHub outcomes back to AI for learning

### 2. Template Management
Create reusable templates based on AI recommendations:
- GitHub issue templates
- PR review checklists
- Release note formats
- Escalation packages

### 3. Workflow Efficiency
- **Batch Operations**: Group similar GitHub operations
- **Prioritization**: Use AI prioritization to guide manual work
- **Checklists**: Implement AI-generated checklists for manual steps
- **Automation**: Consider GitHub Actions for repetitive manual tasks

### 4. Quality Assurance
- **AI Validation**: Manually validate AI recommendations before GitHub actions
- **Documentation**: Always document the rationale for manual GitHub decisions
- **Review**: Regularly review AI-to-manual workflow effectiveness
- **Improvement**: Continuously refine templates and processes

## Template Examples

### GitHub Issue Template (AI-Generated)

**Title**: `[APP] Database Pool Exhaustion - High Priority`

**Description**:
```
## Issue Summary
[AI-generated summary of the problem]

## Root Cause Analysis
[AI-provided root cause analysis]

## Impact Assessment
- Affected Components: [AI-identified components]
- Severity: [AI-assessed severity]
- Business Impact: [AI-described impact]

## Recommended Fix
[AI-suggested fix approach]

## Validation Steps
[AI-provided validation checklist]

## Related Framework Artifacts
- Incident: INC-2026-07-30-001
- Known Issue: KI-APP1-001
- Runbook: RB-APP1-Service-Restart
```

### PR Review Checklist (AI-Generated)

**Pre-Merge Checklist**:
- [ ] Code follows framework conventions
- [ ] No breaking changes to existing APIs
- [ ] Tests added for new functionality
- [ ] Documentation updated
- [ ] No security vulnerabilities introduced
- [ ] Performance impact assessed
- [ ] Rollback plan documented

## Monitoring and Metrics

### Key Metrics to Track

- AI recommendation accuracy rate
- Manual GitHub operation time
- Template usage and effectiveness
- End-to-end workflow completion time
- AI-to-manual handoff success rate

### Quality Metrics

- GitHub issue quality (based on AI templates)
- PR review thoroughness (using AI checklists)
- Knowledge curation accuracy
- Incident resolution time

## Troubleshooting

### AI Recommendations Not Clear
**Problem**: AI provides unclear or incomplete GitHub guidance

**Solution**:
1. Ask AI for more specific recommendations
2. Request templates or checklists
3. Provide more context about GitHub requirements
4. Use framework memory for similar past situations

### Manual GitHub Operations Inefficient
**Problem**: Manual GitHub steps are taking too long

**Solution**:
1. Ask AI to optimize the workflow
2. Create better templates based on AI suggestions
3. Consider GitHub Actions for automation
4. Batch similar operations together

### Quality Issues in Manual Operations
**Problem**: Manual GitHub operations have quality inconsistencies

**Solution**:
1. Enhance AI-generated templates
2. Implement AI-powered quality checklists
3. Add manual review steps
4. Document quality standards in framework

## Future Enhancements

Planned improvements to the manual GitHub workflow:

1. **Enhanced Templates**: More sophisticated AI-generated templates
2. **Workflow Automation**: GitHub Actions integration for repetitive tasks
3. **Quality Metrics**: Automated quality assessment of manual operations
4. **Feedback Learning**: AI learns from manual GitHub operation outcomes

## Training and Onboarding

### Team Member Training

Ensure team members understand:
- How to get clear GitHub recommendations from AI
- How to use AI-generated templates effectively
- How to provide feedback to improve AI recommendations
- Best practices for AI-to-manual workflow transitions

### Documentation Updates

Keep this guide updated with:
- New template examples
- Lessons learned from implementation
- Team feedback on workflow effectiveness
- Process optimization improvements

## Support and Escalation

For issues with this manual GitHub workflow:

1. Check this guide first
2. Consult memory/troubleshooting/ for known issues
3. Check provenance/PROVENANCE-LEDGER.md for similar past issues
4. Escalate to framework governance if needed

---

**Document Version**: 1.0  
**Last Updated**: 2026-07-30  
**Maintained by**: Framework Governance Agent