# Context Loader Configuration

## Purpose
Defines how context is loaded for different request types.

## Context Loading Strategy

### Application-Specific Requests
When request specifies an application:

1. **Load Application README**
   - Path: `apps/[APP]/README.md`
   - Purpose: Application overview, architecture, dependencies

2. **Load Known Issues**
   - Path: `apps/[APP]/known-issues/`
   - Purpose: Recurring problems and resolutions

3. **Load Runbooks**
   - Path: `apps/[APP]/runbooks/`
   - Purpose: Standard procedures and troubleshooting

4. **Load Health Checks**
   - Path: `apps/[APP]/health-checks/`
   - Purpose: Health check configuration

5. **Load Alert Patterns**
   - Path: `apps/[APP]/alerts/`
   - Purpose: Known alert patterns and noise

6. **Load Change History**
   - Path: `apps/[APP]/change-history/`
   - Purpose: Recent changes and their outcomes

### Framework-Level Requests
When request is framework-wide:

1. **Load Memory Index**
   - Path: `memory/MEMORY-INDEX.md`
   - Purpose: Find relevant memory entries

2. **Load Operational Dashboard**
   - Path: `progress/OPERATIONAL-DASHBOARD.md`
   - Purpose: Current operational status

3. **Load Provenance Ledger**
   - Path: `provenance/PROVENANCE-LEDGER.md`
   - Purpose: Recent significant actions

### Incident-Specific Requests
When request is incident-related:

1. **Load Incident Record**
   - Path: `incidents/[INC-ID].md`
   - Purpose: Incident details and timeline

2. **Load App Context** (as above)

3. **Load Memory Troubleshooting**
   - Path: `memory/troubleshooting/`
   - Purpose: Similar issues and fixes

4. **Load Memory Patterns**
   - Path: `memory/patterns/`
   - Purpose: Recurring patterns

### Change-Specific Requests
When request is change-related:

1. **Load Change Record**
   - Path: `apps/[APP]/change-history/[change-id].md`
   - Purpose: Change details and validation

2. **Load App Context** (as above)

3. **Load Memory Decisions**
   - Path: `memory/decisions/`
   - Purpose: Relevant architectural/operational decisions

## Context Relevance Scoring

When loading context, score relevance:
- **High (10)**: Direct match (e.g., specific KI for same issue)
- **Medium (5)**: Related (e.g., KI for similar component)
- **Low (2)**: General (e.g., general troubleshooting guide)

Load context with relevance ≥ 5 by default. Load lower relevance if explicitly requested.

## Context Limits

To avoid context overflow:
- Maximum files per request: 20
- Maximum total tokens: 50,000
- Prioritize by relevance score
- If limit exceeded, ask user to narrow scope

## Context Caching

Cache frequently accessed context:
- Application READMEs (cache time: 1 hour)
- Memory index (cache time: 30 minutes)
- Operational dashboard (cache time: 5 minutes)

Invalidate cache when:
- File is modified
- New knowledge article created
- Incident status changes
