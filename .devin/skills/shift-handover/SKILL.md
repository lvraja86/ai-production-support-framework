---
name: shift-handover
description: Generate shift handover documents to ensure information continuity.
---

# Shift Handover Workflow

## Purpose
Generate shift handover documents to ensure information continuity.

## Trigger
- End of shift (morning, evening, night)
- On-demand handover request

## Workflow Steps

### 1. Status Aggregation
- Load current operational status from progress/OPERATIONAL-DASHBOARD.md
- Review active incidents from incidents/
- Check pending changes in reports/change-management/
- Review open alerts and monitoring status
- Identify pending action items

### 2. Knowledge Updates
- Compile new KIs created during shift
- Compile new runbooks created during shift
- Identify any significant updates

### 3. Handover Document Generation
- Use templates/shift-handover-template.md
- Include:
  - Shift summary (overall status)
  - Active incidents (status, next steps)
  - Pending changes (scheduled, in progress)
  - Open alerts (attention required)
  - Known issues (new or recurring)
  - Action items (owner, deadline)
  - System status (any degradations)
  - Knowledge updates
  - Notes for incoming shift

### 4. Completeness Verification
- Verify no dropped items
- Ensure all action items have owners
- Verify incident status is clear

### 5. Documentation
- Store handover in checklists/daily/
- Document in provenance/PROVENANCE-LEDGER.md

## Expected Output
- Complete shift handover document
- No dropped items
- Provenance entry

## Success Criteria
- On-time completion: 100% per shift
- Dropped items: 0
- Action item clarity: 100%

## Time Target
- Complete within 15 minutes of shift end
