# Prompt Library

## Purpose
Complete library of reusable prompt templates for the AI Production Support Framework.

## Organization
Prompts are organized by functional category for easy discovery and use.

## Prompt Categories

### 1. Health Checks (2 prompts)
**Location:** `prompts/health-checks/`

- **sod-prompt.md** - Start of Day health check for each shift
- **sow-prompt.md** - Start of Week extended health check

### 2. Triage (2 prompts)
**Location:** `prompts/triage/`

- **initial-triage.md** - Initial incident triage and classification
- **alert-triage.md** - Alert triage and noise analysis

### 3. Resolution (2 prompts)
**Location:** `prompts/resolution/`

- **root-cause-analysis.md** - Root cause analysis guidance
- **troubleshooting-guide.md** - Troubleshooting procedure generation

### 4. Communication (2 prompts)
**Location:** `prompts/communication/`

- **client-status-update.md** - Client communication for incidents
- **escalation-email.md** - Escalation email generation

### 5. Handover (1 prompt)
**Location:** `prompts/handover/`

- **shift-handover-prompt.md** - Shift transition documentation

### 6. Knowledge (4 prompts)
**Location:** `prompts/knowledge/`

- **curate-raw-file.md** - Raw file to knowledge article curation
- **daily-change-review.md** - Daily change review and documentation
- **draft-runbook.md** - Runbook drafting assistance
- **monthly-analysis-prompt.md** - Monthly incident analysis

### 7. Change Management (2 prompts)
**Location:** `prompts/change-management/`

- **change-risk-assessment.md** - Change risk evaluation and mitigation
- **backout-plan-generator.md** - Comprehensive backout plan creation

### 8. Planning (2 prompts)
**Location:** `prompts/planning/`

- **sprint-planning.md** - Operational sprint planning
- **capacity-planning.md** - Team capacity and resource planning

### 9. Compliance (2 prompts)
**Location:** `prompts/compliance/`

- **audit-preparation.md** - Compliance audit preparation
- **security-review.md** - Security and compliance review

## Total Prompts: 19

## Usage Guidelines

1. **Select Appropriate Prompt**: Choose the prompt that matches your current task
2. **Customize Placeholders**: Replace bracketed placeholders with actual values
3. **Provide Context**: Include relevant context from apps/, memory/, or other sources
4. **Follow Expected Output**: Use the prompt's expected output format for consistency
5. **Check Dependencies**: Ensure required dependencies are available before using

## Prompt Development

When creating new prompts:
1. Follow the established template structure
2. Include clear "When to Use" guidance
3. Specify expected output format
4. List dependencies on framework components
5. Place in appropriate category directory
6. Update this library documentation

## Maintenance

- Review prompts quarterly for effectiveness
- Update prompts based on operational feedback
- Add new prompts as operational needs evolve
- Archive deprecated prompts rather than deleting

## Version History

- **v1.0** (2026-07-28): Initial library with 13 prompts
- **v1.1** (2026-07-28): Added 6 additional prompts (change-management, planning, compliance)
