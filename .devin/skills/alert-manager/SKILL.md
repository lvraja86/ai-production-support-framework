---
name: alert-manager
description: Manages alert triage, noise reduction, and suppression rules.
---

# Alert Manager Skill

## Purpose
Manages alert triage, noise reduction, and suppression rules.

## When to Use
- Alert triage required
- Noise pattern analysis
- Alert suppression rule creation
- Alert-to-incident correlation

## Capabilities
- Alert triage and classification
- Noise pattern identification
- Suppression rule management
- Alert-to-incident correlation
- Alert trend analysis

## Workflow
1. Receive alert details
2. Load apps/[APP]/alerts/ for patterns
3. Check memory/patterns/ for false positives
4. Classify alert (actionable/informational/noise)
5. Determine incident creation need
6. If noise: analyze patterns, recommend suppression
7. Track noise ratio improvement
8. Document triage decisions

## Output
Alert classification with reasoning, incident recommendation, and suppression recommendations.

## Dependencies
- apps/[APP]/alerts/
- memory/patterns/
