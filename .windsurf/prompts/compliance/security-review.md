# Security Review Prompt

## Purpose
Review changes and operations for security compliance and risks.

## When to Use
- Security review of proposed changes
- Regular security posture assessment
- When security incidents or vulnerabilities are identified

## Prompt Template

I need to perform a security review.

**Review Scope:**
- **Review Type**: [Change review/Posture assessment/Incident response]
- **Application**: [APP-CODE]
- **Change/Activity**: [Description of what's being reviewed]

**Security Context:**
- **Data Classification**: [Public/Internal/Confidential/PII]
- **Compliance Requirements**: [PCI/SOX/HIPAA/Other]
- **Previous Security Issues**: [Any known vulnerabilities or incidents]

Please provide:

1. **Security Risk Assessment** - What security risks exist
2. **Compliance Check** - Does this meet applicable security standards
3. **Data Protection** - How is sensitive data protected
4. **Access Control** - Who has access and is it appropriate
5. **Encryption Requirements** - Are encryption standards met
6. **Audit Trail** - Is there proper logging and auditability
7. **Vulnerability Assessment** - Any known vulnerabilities
8. **Mitigation Recommendations** - How to address security concerns
9. **Approval Decision** - Approve/Approve with conditions/Reject

## Expected Output
Security-focused risk assessment with compliance validation and mitigation recommendations.

## Dependencies
- memory/vendor/ for security vendor information
- memory/decisions/ for security policies
- apps/[APP]/docs/ for application security context
