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

## Workflow Steps

### 1. Email Collection
- Review operational emails from the shift
- Identify emails containing knowledge worth capturing
- Move relevant emails to raw/_inbox/

### 2. Content Extraction
- Use raw-file-processor sub-agent
- Extract key information from emails
- Classify content type (KI, runbook, procedure, pattern)

### 3. Knowledge Curation
- Use knowledge-curator skill
- Load appropriate template from templates/
- Apply naming conventions
- Create structured knowledge article
- Store in apps/[APP]/ subdirectory

### 4. Memory Updates
- Use memory-extractor skill
- Extract patterns and lessons
- Update memory/ with extracted content
- Update memory/MEMORY-INDEX.md

### 5. File Management
- Move processed files to raw/_reviewed/
- Document curation in provenance/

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
