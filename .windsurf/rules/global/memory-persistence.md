# Memory Persistence Rule

## Purpose
Ensure the memory system is updated after significant interactions to enable continuous learning.

## Applicability
This rule applies to all agents and skills that interact with incidents, changes, or knowledge curation.

## When to Update Memory

### After Incident Resolution
- Extract lessons learned
- Identify patterns worth documenting
- Note decisions made during resolution
- Update memory/lessons/, memory/patterns/, memory/decisions/

### After Change Completion
- Extract lessons from change outcomes
- Document decisions made
- Update memory/lessons/, memory/decisions/

### After Knowledge Curation
- Extract patterns from curated content
- Identify lessons learned
- Update memory/patterns/, memory/lessons/

### After Framework Changes
- Document architectural decisions
- Update memory/decisions/

## Memory Entry Requirements

### Quality Standards
- **Accuracy**: Verify before storing
- **Clarity**: Clear and actionable
- **Context**: Include sufficient context
- **References**: Link to related artifacts
- **Timestamp**: Creation and last update dates

### Naming Conventions
- Decisions: MEM-DEC-{NNN}-{Short-Title}.md
- Patterns: MEM-PAT-{NNN}-{Short-Title}.md
- Lessons: MEM-LES-{NNN}-{Short-Title}.md
- Conventions: MEM-CON-{NNN}-{Short-Title}.md
- Troubleshooting: MEM-TRB-{NNN}-{Short-Title}.md
- Vendor: MEM-VEN-{NNN}-{Short-Title}.md

### Index Updates
- Update memory/MEMORY-INDEX.md after each entry
- Include keywords and tags
- Cross-reference related entries

## Enforcement

### Automatic Extraction
- Use memory-extractor skill after significant interactions
- Framework Governance Agent verifies memory updates weekly

### Manual Review
- Review memory entries quarterly for accuracy and relevance
- Archive obsolete entries
- Update stale entries

## Non-Compliance

If memory not updated when required:
1. Flag as governance violation
2. Request retrospective memory entry
3. Document violation in provenance
4. Implement process to prevent recurrence

## Metrics
- Memory entries per month: Target ≥ 5
- Memory index currency: 100%
- Memory accuracy: ≥ 95%
