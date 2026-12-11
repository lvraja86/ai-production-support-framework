---
description: "When adding or modifying agents in .devin/agents/, always assign a model: pin per the tier table in .devin/skills/model-selector/SKILL.md"
trigger: always_on
---

# Agent Model Pinning

Every file in `.devin/agents/*.md` must have a `model:` field in its YAML frontmatter.

- Use family short names only: `opus`, `gpt`, `swe` (they resolve to the latest version — do not pin dated/versioned IDs).
- `opus` is reserved for Tier 3 agents requiring frontier reasoning (currently: incident-commander-agent, change-management-agent, framework-governance-agent).
- `gpt` for Tier 2 moderate analysis; `swe` for Tier 1 routine tasks.
- Full tier definitions: `.devin/skills/model-selector/SKILL.md` → "Subagent Model Pinning (Devin)".
- The master orchestrator (`max-nesting: 2`) may spawn these profiles; an unpinned agent falls back to the default subagent model, which bypasses cost controls.
