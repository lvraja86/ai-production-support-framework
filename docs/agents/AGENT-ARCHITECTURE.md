---
name: AGENT-ARCHITECTURE
description: Agent Architecture
---

# Agent Architecture

## Hierarchy Overview

The framework uses a hierarchical agent model where a master orchestrator routes requests to specialized primary agents, which delegate sub-tasks to focused sub-agents.

```
                    ┌──────────────────────┐
                    │  Master Orchestrator  │
                    │       Agent           │
                    └──────────┬───────────┘
                               │
        ┌───────┬───────┬──────┼──────┬───────┬───────┬───────┬───────┬───────┬───────┐
        ▼       ▼       ▼      ▼      ▼       ▼       ▼       ▼       ▼       ▼       ▼
   ┌────────┐┌────────┐┌────────┐┌────────┐┌────────┐┌────────┐┌────────┐┌────────┐┌────────┐┌────────┐┌────────┐
   │ Health ││Incident││ Alert  ││ Change ││Handover││Knowl-  ││Report- ││Onboard││Frame-  ││Memory  ││Govern- │
   │ Check  ││Command ││Monitor ││Manage  ││ Agent  ││edge    ││ing     ││ing     ││work    ││Manage  ││ance    │
   │ Agent  ││ Agent  ││ Agent  ││ Agent  ││        ││Curator ││ Agent  ││ Agent  ││Govern  ││ Agent  ││ Agent  │
   └────────┘└────────┘└────────┘└────────┘└────────┘└────────┘└────────┘└────────┘└────────┘└────────┘└────────┘
```

## Concurrency Model

- **Sequential**: Primary agents execute sequentially when dependencies exist
- **Parallel**: Independent primary agents can execute in parallel
- **Delegation**: Primary agents delegate to sub-agents as needed
- **Orchestration**: Master orchestrator manages routing and coordination

## Agent Responsibilities

### Master Orchestrator
- Routes all incoming requests to appropriate primary agents
- Manages agent coordination and dependencies
- Handles context loading and memory retrieval
- Ensures provenance recording

### Primary Agents (10)
1. **Health Check Agent** - SOD/SOW health checks, system monitoring
2. **Incident Commander Agent** - Incident triage, escalation, resolution
3. **Alert Monitoring Agent** - Alert triage, noise reduction, suppression
4. **Change Management Agent** - Change validation, risk assessment
5. **Handover Agent** - Shift handover documentation and coordination
6. **Knowledge Curator Agent** - Knowledge curation, KB management
7. **Reporting Agent** - Reports, dashboards, metrics
8. **Onboarding Agent** - New application onboarding
9. **Framework Governance Agent** - Framework maintenance and improvements
10. **Memory Management Agent** - Memory system management

### Sub-Agents (23)
Focused specialists that handle specific sub-tasks delegated by primary agents.

## Implementation
All agents are implemented via prompt configuration - no custom runtime needed. Each agent has a dedicated markdown file defining its purpose, capabilities, and interaction patterns.
