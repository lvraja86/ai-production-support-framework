# Root Cause Analysis Prompt

## When to Use
Use this prompt to perform root cause analysis during incident resolution.

## Prompt
```
Perform root cause analysis for incident [INC#]:

Available information:
- Symptoms: [symptoms]
- Logs: [log sources or excerpts]
- Timeline: [incident timeline]
- Changes: [recent changes]

Analyze:
1. Parse and analyze logs for error patterns
2. Correlate events across the timeline
3. Identify potential root causes
4. Check memory/troubleshooting/ for similar issues
5. Consult runbooks/ for resolution procedures

Generate root cause analysis with:
- Summary of findings
- Root cause determination
- Contributing factors
- Resolution recommendations
- Prevention measures
```

## Expected Output
- Root cause analysis
- Resolution recommendations
- Prevention measures
