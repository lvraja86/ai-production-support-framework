# Daily Change Review Prompt

## When to Use
Use this prompt to review scheduled changes for the day.

## Prompt
```
Review today's scheduled changes for my applications.

Load scheduled changes and analyze:
1. Load change requests for today
2. For each change:
   - Load app dependencies from apps/[APP]/
   - Check change-history/ for similar changes
   - Assess risk (complexity, impact, timing)
   - Generate risk score (Low/Medium/High/Critical)
   - Review implementation plan
   - Validate backout plan
3. Check for change conflicts
4. Assess cumulative impact

Generate daily change review report with:
- Summary of scheduled changes
- Risk scores for each change
- Implementation plans
- Backout plans
- Conflict analysis
- Cumulative impact assessment
- Recommendations
```

## Expected Output
- Daily change review report
- Risk scores and recommendations
- Implementation and backout plans
