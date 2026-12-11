# Shift Handover Prompt

## When to Use
Use this prompt to generate shift handover documents.

## Prompt
```
Generate my shift handover document for [shift: morning/evening/night]

Compile handover information:
1. Load current status from progress/OPERATIONAL-DASHBOARD.md
2. Review active incidents from incidents/
3. Check pending changes in reports/change-management/
4. Review open alerts and monitoring status
5. Identify pending action items
6. Compile knowledge updates or new KIs

Generate handover document using templates/shift-handover-template.md with:
- Shift summary
- Active incidents (status, next steps)
- Pending changes
- Open alerts
- Known issues
- Action items (owner, deadline)
- System status
- Knowledge updates
- Notes for incoming shift
```

## Expected Output
- Complete shift handover document
- All open items tracked
- No dropped items
