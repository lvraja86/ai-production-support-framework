---
name: change-validator
description: Validates planned changes and assesses risk.
---

# Change Validator Skill

## Purpose
Validates planned changes and assesses risk.

## When to Use
- Pre-change validation
- Change risk assessment
- Implementation plan review
- Backout plan validation

## Capabilities
- Risk assessment
- Dependency analysis
- Implementation plan review
- Backout plan validation
- Change history comparison

## Workflow
1. Load change request details
2. Check apps/[APP]/change-history/ for similar changes
3. Analyze dependencies from apps/[APP]/README.md
4. Assess risk factors (complexity, impact, timing)
5. Review implementation plan completeness
6. Validate backout plan feasibility
7. Generate risk score (Low/Medium/High/Critical)
8. Document validation in provenance/

## Output
Change validation with risk score, risk factors, and recommendations.

## Dependencies
- apps/[APP]/change-history/
- apps/[APP]/README.md
