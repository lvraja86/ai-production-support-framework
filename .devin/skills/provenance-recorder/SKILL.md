---
name: provenance-recorder
description: Records provenance for all significant framework actions.
---

# Provenance Recorder Skill

## Purpose
Records provenance for all significant framework actions.

## When to Use
- Incident investigations
- Change validations
- Knowledge curation
- Automation executions
- Significant recommendations

## Capabilities
- Provenance recording
- Audit trail maintenance
- Action documentation
- Timeline tracking
- Compliance verification

## Workflow
1. Receive action details from delegating agent
2. Structure provenance entry with:
   - Timestamp
   - Agent and user
   - Action performed
   - Context and inputs
   - Outputs and results
   - Related artifacts
3. Append to provenance/PROVENANCE-LEDGER.md
4. Verify completeness
5. Return confirmation

## Output
Provenance entry recorded in PROVENANCE-LEDGER.md.

## Dependencies
- provenance/PROVENANCE-LEDGER.md
