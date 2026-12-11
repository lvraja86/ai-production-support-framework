---
name: shift-handover
description: Generate shift handover documents to ensure information continuity.
---

# Shift Handover Workflow

## Purpose
Generate shift handover documents to ensure information continuity.

## Trigger
- End of shift (morning, evening, night)
- On-demand handover request (`/shift-handover`)

## Parameters
- **Shift**: MORNING / EVENING / NIGHT; required for the filename — ask if unspecified

## Workflow Steps

### 1. Status Aggregation
- Spawn `dashboard-sub-agent` to compile current operational status from `progress/OPERATIONAL-DASHBOARD.md`
- **Empty-state rule**: if the dashboard is missing or stale, compile status directly from `incidents/`, `reports/change-management/`, and `apps/*/change-history/` and note the gap in the handover
- Review active incidents from `incidents/`
- Check pending changes in `reports/change-management/`
- Review open alerts and monitoring status
- Identify pending action items

### 2. Knowledge Updates
- Compile new KIs and runbooks created during the shift (scan `apps/*/known-issues/` and `apps/*/runbooks/` by modified date)
- Use `kb-indexer` sub-agent to verify index consistency
- Identify any significant updates

### 3. Handover Document Generation
- Lead with the `handover-agent` profile for document quality and completeness
- Use `templates/shift-handover-template.md`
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
- Spawn `review-sub-agent` (or `witness-reviewer` for formal review) to verify:
  - No dropped items
  - All action items have owners
  - Incident status is clear

### 5. Documentation
- Store handover in `checklists/daily/HANDOVER-{YYYY-MM-DD}-{SHIFT}.md`
- Invoke `provenance-recorder` skill to document in `provenance/PROVENANCE-LEDGER.md`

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
