---
name: knowledge-curation
description: Transform raw information into structured knowledge articles, maintain the knowledge base, and ensure knowledge quality across all applications.
---

# Knowledge Curation Workflow

## Purpose
Transform raw information into structured knowledge articles, maintain the knowledge base, and ensure knowledge quality across all applications.

## Trigger
- New file in `raw/_inbox/`
- Manual knowledge creation request
- Incident resolution requiring documentation
- Knowledge gap identification during operations

## Workflow Steps

### 1. Raw Information Intake
- Lead with the `knowledge-curation-agent` profile
- Monitor `raw/_inbox/` for new files
- Receive manual knowledge requests from engineers
- Identify knowledge gaps during incident resolution
- Classify source type (incident, maintenance, observation, external)

### 2. Content Classification
- Invoke the `knowledge-curator` skill
- Determine article type:
  - Known Issue (KI) - Recurring problems with symptoms, root cause, resolution
  - Runbook - Step-by-step procedures for common operations
  - Procedure - Operational guidelines and best practices
  - Pattern - System behavior patterns and correlations
  - Lesson - Lessons learned from incidents

### 3. Information Extraction
- Spawn `raw-file-processor` for each raw file
- Spawn `extraction-sub-agent` to extract key information based on article type:
  - **Known Issues**: Symptoms, impact, root cause, resolution steps, prevention measures, related systems
  - **Runbooks**: Prerequisites, step-by-step procedures, validation steps, rollback procedures
  - **Procedures**: Purpose, scope, responsibilities, steps, references
  - **Patterns**: Description, frequency, correlation factors, examples
  - **Lessons**: Context, what happened, why it happened, takeaways, action items

### 4. Template Application
- Load appropriate template from `templates/`
- Known Issue: `templates/known-issue-template.md`
- Runbook: `templates/runbook-template.md`
- Procedure: Use closest applicable template
- Postmortem: `templates/postmortem-template.md`

### 5. Naming Convention Application
Apply naming conventions (Appendix G):
- KI: `KI-{APP}-{NNN}-{Short-Title}.md`
- Runbook: `RB-{APP}-{Procedure-Name}.md`
- Example: `KI-APP1-001-Database-Connection-Timeout.md`

### 6. Article Draft Creation
- Create the article as a draft in `raw/_reviewed/` (do NOT publish to `apps/` yet)
- Ensure all required sections are complete
- Verify technical accuracy
- Include relevant tags and keywords for searchability
- Add related article references

### 7. Quality Review (publish gate)
- Spawn `article-reviewer` (or `review-sub-agent` for formal gate) to verify:
  - Article completeness and accuracy
  - Technical correctness
  - Clarity and actionability
  - Naming conventions and proper categorization
- If review fails: fix issues and re-review, or mark as draft for engineer review — do not proceed to publish

### 8. Storage and Organization (publish approved articles only)
- Move the approved article from `raw/_reviewed/` to the appropriate `apps/[APP]/` subdirectory:
  - Known Issues → `apps/[APP]/known-issues/`
  - Runbooks → `apps/[APP]/runbooks/`
  - Procedures → `apps/[APP]/docs/`
  - Health Checks → `apps/[APP]/health-checks/`
- Update `apps/[APP]/README.md` with new article reference

### 9. Memory System Updates
- Invoke the `memory-extractor` skill for systematic extraction
- Spawn `persistence-sub-agent` to write entries:
  - Extract patterns to `memory/patterns/`
  - Document lessons in `memory/lessons/`
  - Record decisions in `memory/decisions/`

### 10. Knowledge Base Indexing
- Spawn `kb-indexer` once to handle all indexing:
  - Update `memory/MEMORY-INDEX.md`
  - Add search keywords and tags to the published article
  - Link related articles
  - Ensure discoverability

### 11. Raw File Management
- Move processed file from `raw/_inbox/` to `raw/_reviewed/`
- Archive obsolete files to `raw/_archived/`
- Maintain audit trail of file movements

### 12. Provenance Documentation
- Invoke `provenance-recorder` skill to document in `provenance/PROVENANCE-LEDGER.md`:
  - Article created/updated with file path
  - Source and reference information
  - Classification decisions
  - Quality issues identified and resolved
  - Memory updates performed

## Expected Output
- Structured knowledge article in appropriate `apps/` location
- Memory system updates (patterns, lessons, decisions)
- Raw file moved to `_reviewed/`
- Provenance ledger entry
- Updated README/index references

## Success Criteria
- Article accuracy: ≥ 95%
- All required sections complete
- Proper naming conventions applied
- Memory system updated with extracted insights
- Provenance documented

## Time Targets
- Simple KI creation: < 30 minutes
- Complex runbook creation: < 2 hours
- Pattern extraction: < 45 minutes
- Quality review: < 15 minutes

## Quality Standards
- **Accuracy**: Verify technical details before publishing
- **Completeness**: Include all relevant context and steps
- **Clarity**: Use clear, actionable language
- **Searchability**: Include relevant tags and keywords
- **Maintenance**: Review and update quarterly

## Error Handling
- If information incomplete, flag for follow-up and create draft
- If technical details uncertain, mark as draft for engineer review
- If classification ambiguous, consult with engineer
- If template missing, use closest match and document gap
- Always maintain curation audit trail

## Integration Points
- `raw/_inbox/` - Incoming raw information
- `apps/[APP]/known-issues/` - Known issues storage
- `apps/[APP]/runbooks/` - Runbooks storage
- `memory/` - Extracted patterns and lessons
- `templates/` - Document templates
- `provenance/PROVENANCE-LEDGER.md` - Audit trail

## Metrics Targets
- Apps with ≥ 1 KI + 1 runbook: 100%
- New articles per month: ≥ 5
- Article accuracy: ≥ 95%
- Raw file processing time: < 24 hours

## Dependencies
- `knowledge-curator` skill
- `knowledge-curation-agent` profile
- `memory-extractor` skill
- `templates/` directory
- `apps/` directory structure
