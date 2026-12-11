# Initial Incident Triage Prompt

## When to Use
Use this prompt when a new incident is reported.

## Prompt
```
New incident for [APP]: [describe symptoms]

Perform initial triage:
1. Load app context from apps/[APP]/
2. Check known-issues/ for recurring problems
3. Check memory/troubleshooting/ for similar issues
4. Check recent changes in change-history/
5. Assess impact and assign priority (P1-P4)
6. Provide initial diagnosis
7. Determine if escalation is needed

Generate a triage report with:
- Priority classification
- Impact assessment
- Initial diagnosis
- Recommended actions
- Escalation recommendation (if applicable)
```

## Expected Output
- Incident triage report
- Priority assignment
- Initial diagnosis
- Action recommendations
