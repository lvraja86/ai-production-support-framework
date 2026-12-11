# Audit Preparation Prompt

## Purpose
Prepare documentation and evidence for compliance audits.

## When to Use
- Preparing for SOX, PCI, SOC2, or other compliance audits
- When auditors request evidence or documentation
- For regular compliance readiness checks

## Prompt Template

I need to prepare for a compliance audit.

**Audit Details:**
- **Audit Type**: [SOX/PCI/SOC2/Internal/Other]
- **Audit Scope**: [Applications/Systems in scope]
- **Audit Period**: [Date range]
- **Auditor Requirements**: [Specific requests or areas of focus]

**Framework Context:**
- **Applications in Scope**: [List of APP codes]
- **Control Framework**: [Which controls apply]
- **Previous Audit Findings**: [Any issues from previous audits]

Please provide:

1. **Evidence Checklist** - What documentation and artifacts to prepare
2. **Control Mapping** - How framework activities map to controls
3. **Provenance Evidence** - Key provenance entries demonstrating compliance
4. **Change Management Evidence** - Changes with proper approval and validation
5. **Incident Management Evidence** - Incidents with proper documentation
6. **Access Control Evidence** - Who has access and authorization
7. **Gap Analysis** - Any areas where evidence may be lacking
8. **Interview Preparation** - Common questions and recommended answers

## Expected Output
Comprehensive audit preparation checklist with evidence mapping and gap analysis.

## Dependencies
- provenance/PROVENANCE-LEDGER.md for activity evidence
- apps/[APP]/change-history/ for change evidence
- incidents/ for incident documentation
