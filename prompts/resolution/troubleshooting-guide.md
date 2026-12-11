# Troubleshooting Guide Prompt

## When to Use
Use this prompt to generate step-by-step troubleshooting guidance.

## Prompt
```
Generate a troubleshooting guide for [APP]: [describe the problem]

Create a step-by-step troubleshooting guide:
1. Load app context from apps/[APP]/
2. Consult runbooks/ for existing procedures
3. Check memory/troubleshooting/ for known fixes
4. Structure as logical diagnostic steps
5. Include validation checkpoints
6. Provide alternative approaches if needed

Generate troubleshooting guide with:
- Problem description
- Prerequisites
- Step-by-step procedures
- Validation checkpoints
- Expected results
- Alternative approaches
- Escalation criteria
```

## Expected Output
- Structured troubleshooting guide
- Step-by-step procedures
- Validation checkpoints
