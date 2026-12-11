# Provenance Required Rule

## Purpose
Ensure all significant framework actions are documented in the provenance ledger.

## Applicability
This rule applies to all agents and skills in the framework.

## Actions Requiring Provenance

### Incident Management
- Incident triage and classification
- Incident investigation and root cause analysis
- Escalation package preparation
- Resolution attempts and validation
- Knowledge base updates from incidents

### Change Management
- Pre-change validation
- Risk assessment and scoring
- Implementation plan review
- Backout plan validation
- Post-change validation
- Change history updates

### Knowledge Curation
- Knowledge article creation
- Knowledge article updates
- Raw file processing
- Memory extraction and updates
- Index updates

### Automation Execution
- SOD/SOW health check execution
- Automated script execution
- Report generation
- Dashboard updates

### Framework Changes
- Agent or skill modifications
- Template updates
- Workflow changes
- Governance rule changes
- Orchestrator configuration changes

## Provenance Entry Format

Each provenance entry must include:
- **Timestamp**: YYYY-MM-DD HH:MM:SS UTC
- **Actor**: Agent name and user (if applicable)
- **Action**: Description of action performed
- **Context**: Inputs and context used
- **Results**: Outputs and outcomes
- **Related Artifacts**: Links to related files
- **Duration**: Execution time (if applicable)

## Enforcement

### Before Action
1. Identify if action requires provenance
2. If yes, prepare provenance entry structure
3. Proceed with action

### After Action
1. Complete provenance entry with results
2. Append to provenance/PROVENANCE-LEDGER.md
3. Verify entry completeness

### Verification
- Framework Governance Agent verifies provenance coverage weekly
- Target: 100% coverage
- Flag gaps for remediation

## Non-Compliance

If provenance is missing:
1. Flag as governance violation
2. Request retrospective documentation
3. Document violation in provenance
4. Implement process to prevent recurrence

## Exceptions

Only exception: Emergency incident response where documentation would delay critical resolution. In such cases:
- Document as soon as practicable
- Flag as retrospective entry
- Note emergency context
