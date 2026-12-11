---
name: email-curation
description: Curate operational emails and communications into knowledge articles.
---

# Email Curation Workflow

## Purpose
Curate operational emails and communications into knowledge articles.

## Trigger
- End of shift
- After significant incident
- After change completion

## Parameters
- **Time range / source**: which emails or files to curate; if unspecified, default to current shift

## Workflow Steps

### 1. Email Collection
- Review operational emails from the shift
- Identify emails containing knowledge worth capturing
- Move relevant emails to `raw/_inbox/`
- **Empty-state rule**: if no emails contain curatable knowledge, report "nothing to curate" and stop — do not create articles from thin content

### 2. Content Extraction
- Lead with the `knowledge-curation-agent` profile
- Spawn `raw-file-processor` sub-agent for each collected file
- Spawn `extraction-sub-agent` to extract key information
- Classify content type (KI, runbook, procedure, pattern)
- **Failure rule**: if extraction fails for one file, skip it, note it in the report, and continue with the rest

### 3. Knowledge Curation
- Invoke the `knowledge-curator` skill
- Load appropriate template from `templates/`
- Apply naming conventions
- Create structured knowledge article
- Store in `apps/[APP]/` subdirectory
- Spawn `article-reviewer` for quality review before publishing

### 4. Memory Updates
- Invoke the `memory-extractor` skill
- Spawn `extraction-sub-agent` for patterns/lessons
- Spawn `persistence-sub-agent` to write memory entries
- Spawn `kb-indexer` to update `memory/MEMORY-INDEX.md`

### 5. File Management
- Move processed files to `raw/_reviewed/`
- Invoke `provenance-recorder` skill for the audit trail

## Expected Output
- Knowledge articles created
- Memory entries updated
- Files processed and archived
- Provenance entry

## Success Criteria
- All relevant emails curated
- Knowledge base updated
- Memory system updated

## Time Target
- Complete within 30 minutes of shift end
