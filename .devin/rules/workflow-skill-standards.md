---
description: "Workflow skills in .devin/skills/ must include Parameters, empty-state rules, and failure rules"
trigger: always_on
---

# Workflow Skill Standards

Every workflow skill (the 13 operational workflows: sod-health-check, shift-handover, incident-management, etc.) must contain:

1. **`## Parameters`** — required inputs (shift, month, app, date range) with defaults and when to ask the user.
2. **Empty-state rules** — explicit behavior when there's no data (e.g., "report zero incidents," "insufficient data — run X first"). Never fabricate results or mark things healthy/passing without evidence.
3. **Failure rules** — per-item failures degrade gracefully (mark Unknown/Degraded, continue with remaining items); only abort when the workflow's own inputs can't be loaded.
4. **Explicit delegation** — each step names the `.devin/agents/` profile, capability skill, or sub-agent it invokes. Workflows compose; they don't re-implement capability logic.
5. **Provenance** — every workflow ends with `provenance-recorder` skill invocation.
