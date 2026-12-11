# Backout Plan Generator Prompt

## Purpose
Generate comprehensive backout plans for production changes.

## When to Use
- Creating change requests
- During change review to validate backout plans
- When changes fail and need to execute backout

## Prompt Template

I need to create a backout plan for a production change.

**Change Details:**
- **Change ID**: [CHANGE-XXXX]
- **Application**: [APP-CODE]
- **Change Description**: [What will be changed]
- **Change Type**: [Configuration/Code/Infrastructure/Data/Patch]
- **Current State**: [Description of current system state]
- **Target State**: [Description of desired state after change]
- **Change Window**: [Date/Time]
- **Estimated Duration**: [Minutes/Hours]

Please provide a comprehensive backout plan including:

1. **Backout Triggers** - What conditions would trigger backout
2. **Backout Procedure** - Step-by-step backout steps
3. **Backout Duration** - Time required to backout
4. **Data Impact** - What data changes need to be reverted
5. **Configuration Impact** - What configs need to be reverted
6. **Service Impact** - Will services need restart
7. **Verification Steps** - How to verify successful backout
8. **Communication Plan** - Who to notify during backout
9. **Success Criteria** - How to confirm system is stable after backout

## Expected Output
Detailed, step-by-step backout plan with clear triggers and verification steps.

## Dependencies
- apps/[APP]/runbooks/ for standard procedures
- memory/patterns/ for known backout issues
- memory/decisions/ for previous backout experiences
