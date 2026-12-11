# Alert Triage Prompt

## When to Use
Use this prompt to triage incoming alerts.

## Prompt
```
Triage this alert:
- Source: [alert source]
- Application: [APP]
- Severity: [severity]
- Message: [alert message]

Perform alert triage:
1. Load apps/[APP]/alerts/ for known patterns
2. Check memory/patterns/ for false positive patterns
3. Classify as actionable/informational/noise
4. Determine if incident creation is needed
5. Recommend suppression if noise

Provide classification with:
- Classification (actionable/informational/noise)
- Reasoning
- Incident recommendation (yes/no)
- Suppression recommendation (if applicable)
```

## Expected Output
- Alert classification
- Reasoning
- Incident and suppression recommendations
