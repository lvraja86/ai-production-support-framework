# Monthly Analysis Prompt

## When to Use
Use this prompt to generate monthly incident analysis reports.

## Prompt
```
Generate the monthly incident analysis for [month: YYYY-MM]

Analyze incidents for the month:
1. Load incident data from incidents/
2. Calculate incident volume and trends
3. Analyze MTTR (target: ≤ 7 hours, ≤ 5% MoM reduction)
4. Identify recurring issues (target: ≤ 10%)
5. Count P1/P2 incidents (target: 0)
6. Analyze by application and priority
7. Identify patterns and correlations
8. Generate recommendations

Generate monthly analysis using templates/monthly-incident-analysis-template.md with:
- Executive summary
- Incident volume and trends
- MTTR analysis
- Recurring issue analysis
- P1/P2 incident review
- Application breakdown
- Patterns and correlations
- Recommendations for improvement
```

## Expected Output
- Comprehensive monthly analysis
- MTTR and trend analysis
- Actionable recommendations
