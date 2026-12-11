---
name: model-selector
description: Intelligently routes tasks between local qwen2.5-coder:7b (Ollama) and cloud SWE-1.6 based on task complexity, criticality, and cost considerations.
---

# Model Selector Skill

## Purpose
Intelligently routes tasks between local qwen2.5-coder:7b (Ollama) and cloud SWE-1.6 based on task complexity, criticality, and cost considerations.

## Task Complexity Categories

### Tier 1: Simple (Use Local qwen2.5-coder:7b)
**Characteristics:**
- Self-contained, single-file operations
- Well-defined input/output
- Routine or repetitive tasks
- Low criticality
- Context < 10K tokens

**Examples:**
- Code generation for specific functions
- Text summarization
- Documentation generation
- Log file parsing
- Health check report generation
- SOD/SOW checklist completion
- Simple refactoring (single file)
- Code explanation requests
- Routine data formatting

**Model:** qwen2.5-coder:7b via `local-llm` skill

### Tier 2: Moderate (Use Cloud SWE-1.6)
**Characteristics:**
- Multi-file operations
- Requires cross-file context
- Medium criticality
- Context 10K-32K tokens
- Some reasoning required

**Examples:**
- Multi-file refactoring
- Change validation with risk assessment
- Incident triage and analysis
- Knowledge curation with nuance
- Log analysis across multiple sources
- Cross-system dependency analysis
- Pattern recognition in logs
- Memory extraction from interactions

**Model:** SWE-1.6 (cloud)

### Tier 3: Complex (Use Cloud SWE-1.6)
**Characteristics:**
- Deep reasoning required
- High criticality
- Production impact
- Context > 32K tokens
- Multiple tool coordination
- Architectural decisions

**Examples:**
- Production incident response
- Complex multi-system refactors
- Architectural decision analysis
- Change risk assessment with backout planning
- Escalation package generation
- Framework governance decisions
- Complex troubleshooting with cross-system dependencies
- Knowledge base restructuring

**Model:** SWE-1.6 (cloud)

## Decision Matrix

| Factor | Local Model | Cloud Model |
|--------|-------------|-------------|
| Task Complexity | Simple/Moderate | Moderate/Complex |
| Criticality | Low/Medium | High |
| Context Size | < 32K tokens | Any size |
| Production Impact | None/Low | High |
| Reasoning Depth | Low/Medium | High |
| Cost Sensitivity | High | Low |
| Offline Capable | Yes | No |
| Quality Requirement | Good | Excellent |

## Routing Logic

```python
def select_model(task_info):
    """
    Determines which model to use based on task characteristics.

    Args:
        task_info: dict with keys:
            - task_type: str (incident, health_check, knowledge, etc.)
            - complexity: str (simple, moderate, complex)
            - criticality: str (low, medium, high)
            - context_size: int (estimated tokens)
            - production_impact: bool
            - offline_required: bool

    Returns:
        str: "local" or "cloud"
    """
    # Force local if offline required
    if task_info.get('offline_required', False):
        return 'local'

    # Force cloud for high criticality/production impact
    if task_info.get('criticality') == 'high' or task_info.get('production_impact', False):
        return 'cloud'

    # Use local for simple tasks
    if task_info.get('complexity') == 'simple':
        return 'local'

    # Use cloud for complex tasks
    if task_info.get('complexity') == 'complex':
        return 'cloud'

    # Default to cloud for moderate (better quality)
    return 'cloud'
```

## Integration with Master Orchestrator

Add model selection to routing logic:

### Health Check Tasks
- SOD checklist generation → Local (Tier 1)
- SOW checklist generation → Local (Tier 1)
- Health report generation → Local (Tier 1)
- Infrastructure verification → Cloud (Tier 2 - if cross-system)

### Incident Tasks
- Incident triage → Cloud (Tier 2)
- Incident investigation → Cloud (Tier 3)
- Escalation package → Cloud (Tier 3)
- Post-incident review → Cloud (Tier 2)

### Knowledge Tasks
- Simple knowledge entry → Local (Tier 1)
- Knowledge curation with analysis → Cloud (Tier 2)
- Knowledge base restructuring → Cloud (Tier 3)

### Change Tasks
- Simple change documentation → Local (Tier 1)
- Change validation → Cloud (Tier 2)
- Post-change validation → Cloud (Tier 2)
- Risk assessment → Cloud (Tier 3)

## Subagent Model Pinning (Devin)

Cloud model selection for spawned subagents is enforced via the `model:` field in `.devin/agents/*.md` frontmatter — this overrides the default subagent model at spawn time:

| Tier | `model:` value | Agents |
|------|----------------|--------|
| Tier 3 (complex/critical) | `opus` | incident-commander, change-management, incident-analyzer, log-analysis, escalation, resolution, framework-governance, review, witness-reviewer + related sub-agents |
| Tier 2 (moderate) | `gpt` | master-orchestrator, knowledge-curation, alert-monitoring, triage, health-check, provenance + related sub-agents |
| Tier 1 (routine) | `swe` | handover, reporting, onboarding, memory-management, dashboard, comms, kb-indexer, raw-file-processor, trend-reporter + related sub-agents |

Note: `model:` only accepts Devin cloud models. Local Ollama inference (Tier 1 cost savings) is still invoked on demand via the `local-llm` skill / Ollama MCP tools inside a subagent's workflow — it cannot be pinned as a subagent's `model:`.

## Fallback Strategy

1. **Try local first** for Tier 1 tasks
2. **Evaluate quality** - if response is insufficient, escalate to cloud
3. **User override** - allow user to specify model preference
4. **Error handling** - if local model fails, fall back to cloud

## Cost Tracking

Track cost savings in memory/cost-tracking/:
- Tasks routed to local model
- Estimated token savings
- Cloud API usage reduction
- Performance metrics (local vs cloud)

## Implementation Checklist

- [ ] Add model selection logic to master orchestrator
- [ ] Update agent definitions to specify model preference
- [ ] Create cost tracking system
- [ ] Add user override mechanism
- [ ] Implement fallback logic
- [ ] Document model selection in provenance
- [ ] Monitor quality of local model outputs
- [ ] Adjust thresholds based on experience

## Usage Example

```
User: "Generate SOD health check report"
→ Model Selector: Tier 1 (simple, routine, low criticality)
→ Route to: local-llm skill (qwen2.5-coder:7b)
→ Cost: $0 (local)

User: "Triage P1 incident with production impact"
→ Model Selector: Tier 3 (complex, high criticality, production impact)
→ Route to: SWE-1.6 (cloud)
→ Cost: Cloud tokens (justified by criticality)
```

## Dependencies
- Ollama MCP server configured
- local-llm skill available
- Cloud model access (SWE-1.6)
- Master orchestrator agent updated
