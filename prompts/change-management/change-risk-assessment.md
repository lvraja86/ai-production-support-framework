# Change Risk Assessment Prompt

## Purpose
Assess the risk level of proposed changes and recommend mitigation strategies.

## When to Use
- Before implementing any production change
- During change review meetings
- When evaluating change requests from other teams

## Prompt Template

I need to assess the risk of a proposed production change.

**Change Details:**
- **Change ID**: [CHANGE-XXXX]
- **Application**: [APP-CODE]
- **Change Type**: [Configuration/Code/Infrastructure/Data/Patch]
- **Change Description**: [Brief description of what will change]
- **Scheduled Window**: [Date/Time]
- **Estimated Duration**: [Minutes/Hours]
- **Rollback Plan**: [Yes/No - describe if yes]
- **Testing Performed**: [Unit/Integration/UAT/None]
- **Dependencies**: [Other systems or changes]

Please provide:
1. **Risk Level** (Low/Medium/High/Critical) with justification
2. **Blast Radius Assessment** - what systems could be affected
3. **Failure Scenarios** - what could go wrong
4. **Mitigation Recommendations** - how to reduce risk
5. **Pre-Change Checklist** - what to verify before starting
6. **Post-Change Validation** - what to verify after completion
7. **Approval Recommendation** (Approve/Approve with conditions/Reject)

## Expected Output
Structured risk assessment with clear recommendations and validation steps.

## Dependencies
- apps/[APP]/change-history/ for context
- memory/decisions/ for previous similar changes
- memory/patterns/ for known failure modes
