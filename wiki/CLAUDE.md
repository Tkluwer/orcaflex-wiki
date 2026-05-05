# OrcaFlex Wiki Maintenance Schema

This document tells the LLM how to maintain the OrcaFlex knowledge base wiki. Follow these conventions for all ingest, query, lint, and synthesis operations.

## Project Layout

```
orcaflex-crawler/
  data/                         # IMMUTABLE - raw sources, never write here
    raw/OrcaFlex/pages/         # 539 content-addressed .html files
    raw/OrcFxAPI/pages/         # 478 content-addressed .html files
    metadata/OrcaFlex/          # url_index.json, crawl_log.json, etc.
    metadata/OrcFxAPI/          # url_index.json, crawl_log.json, etc.
  wiki/                         # LIVE - LLM-maintained markdown knowledge base
    CLAUDE.md                   # This file
    index.md                    # Content-oriented catalog by category
    log.md                      # Chronological append-only record
    orcaflex/                   # OrcaFlex product documentation namespace
      _overview.md              # What is OrcaFlex, navigation hub
      source-summaries/         # One comprehensive distillate per source HTML page
      entities/                 # Object type pages (Line, Vessel, 6DBuoy, etc.)
      concepts/                 # Theory, equations, workflows
      comparisons/              # Side-by-side analyses
    orcfxapi/                   # OrcFxAPI developer reference namespace
      _overview.md              # What is OrcFxAPI, navigation hub
      source-summaries/         # One comprehensive distillate per source HTML page
      c-api/                    # C_* function reference pages
      structs/                  # T* struct definition pages
      python/                   # Python class/method reference pages
      matlab/                   # MATLAB function reference pages
      concepts/                 # API concepts (threading, error handling, etc.)
      external-functions/       # External function system
      comparisons/              # Side-by-side analyses
    synthesis/                  # Cross-product pages bridging OrcaFlex <-> OrcFxAPI
```

**Two product namespaces**: `orcaflex/` (product docs) and `orcfxapi/` (API reference). Cross-cutting content goes in `synthesis/`.

**Immutable raw data**: `data/raw/` is read-only. The wiki references it via `source_hash` frontmatter fields but never writes there.

## Source Resolution

Use `data/metadata/{product}/url_index.json` to map original URLs to hash filenames.

```json
{
  "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Introduction.htm": "pages/6d132a2f...html",
  ...
}
```

- **URL slug**: The part after `/Content/html/` and before `.htm`. E.g., `Introduction`, `Pythonreference,Model`, `C_CreateObject`.
- **Hierarchy**: Commas in slugs separate parent from subtopic. `Pythonreference,Model` = Model under Pythonreference.
- **tocPath**: The `MadCap:tocPath` attribute on `<html>` gives the MadCap Flare navigation hierarchy (pipe-separated).
- **Hash file**: Content-addressed filename in `data/raw/{product}/pages/`. Always resolve through url_index.json — never hardcode.

## Page Types

Six page types, each with frontmatter and structure. ALL wiki pages must follow their template.

### Type 1: source-summary

One per crawled HTML page. **Must preserve ALL substantive content.** This is the mapping layer between raw sources and synthesized knowledge.

**File path**: `{product}/source-summaries/{url-slug}.md`
- Commas in slugs stay as commas: `Pythonreference,Model.md`
- Preserve original casing from the URL

**Template**:

```markdown
---
title: "{<h1> heading from source}"
product: "{OrcaFlex|OrcFxAPI}"
type: source-summary
source_url: "{full original URL}"
toc_path: "{MadCap:tocPath attribute value}"
source_hash: "{SHA1-filename.html}"
topics: [{comprehensive topic tags for Dataview}]
entities_referenced: [{entity names discussed on this page}]
concepts_referenced: [{concept names discussed on this page}]
related_pages: [{wiki paths to closely related source-summaries}]
last_ingested: "{YYYY-MM-DD}"
---
# {Title}

## Summary
{3-5 sentence distillation: what this page covers, why it matters, context}

## Key Content
{All substantive content, organized under the source's own <h2>/<h3> headings.
 Preserve equations as $...$ (inline) or $$...$$ (display) verbatim.
 Convert <table> elements to markdown tables — preserve ALL columns and rows.
 Convert <ul>/<ol> to markdown lists — preserve ALL items.
 Convert <pre>/<code> blocks to fenced code blocks with language tag.
 Preserve ALL caveats, warnings, and notes from the source.}

## Cross-References
{All <a href> links from the source, resolved to wiki paths where target pages exist.
 For links to pages not yet ingested: note the URL but don't create broken wiki links.
 Format: [[path/to/page.md|display text]] for pages that exist in wiki.}
```

**Rules for source-summaries**:
- Never drop information. Tables must be complete. Lists must be complete.
- MathJax equations (`$...$`, `$$...$$`) are preserved exactly as LaTeX.
- Custom macros like `\urm{}`, `\CD{}` are preserved — they render in Obsidian with MathJax plugin.
- A page that is mostly a table of links or an index should still capture that structure.
- The `entities_referenced` and `concepts_referenced` frontmatter lists must be thorough — every entity/concept mentioned should be tagged.

### Type 2: entity

Synthesized from ALL source-summaries about an object type, struct, or class. Entity pages are the wiki's crown jewels — thorough, accurate, well-linked.

**File path**: `{product}/entities/{PascalCaseName}.md`

**Template**:

```markdown
---
title: "{EntityName}"
product: "{OrcaFlex|OrcFxAPI|both}"
type: entity
category: "{object|struct|class|interface|type}"
topics: [{comprehensive tags}]
source_pages: [{ALL source-summaries that discuss this entity, as wiki paths}]
related_entities: [{other entity page paths}]
related_concepts: [{concept page paths}]
---
# {Entity Name}

## Overview
{What it is, what problem it models/solves, how it fits in the broader system.
 Start with plain language, then add technical precision.}

## Purpose & Typical Use
{When you'd use this, what scenarios it covers, what it replaces or complements}

## Key Properties / Members
| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
{Complete table from ALL source pages. Every property documented.
 For objects with many properties, group under sub-headings by category.}

## Relationships
{How it connects to other entities:
 - Contains / is contained by
 - References / is referenced by
 - Depends on / is a dependency for
 - Extends / implements}

## Common Workflows
{Step-by-step for typical operations involving this entity.
 Include code examples where available from source-summaries.}

## Gotchas & Notes
{Non-obvious behavior, limitations, version differences, things that trip people up.
 Collect these from ALL source-summaries — individual pages may only mention one.}

## See Also
- [[path/to/RelatedEntity.md]] — {why related}
- [[path/to/concept.md]] — {why relevant}
```

### Type 3: reference

API function, method, or property reference. Used for OrcFxAPI C functions, Python class methods, MATLAB functions.

**File path**: `orcfxapi/{c-api|python|matlab}/{FunctionName}.md`

**Template**:

```markdown
---
title: "{function/class/method name}"
product: "OrcFxAPI"
type: reference
language: "{C|Python|MATLAB}"
signature: "{full function/method signature}"
source_pages: [{source-summary wiki paths}]
related_functions: [{other reference page paths}]
topics: [{tags}]
---
# {Name}

## Signature
```{language}
{signature}
```

## Description
{What it does, when to call it, side effects, thread safety}

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
{Complete parameter table from source}

## Returns
| Type | Description |
|------|-------------|
{Return value details including error/exception conditions}

## Example
```{language}
{Code example — use the one from the source if good, synthesize a clearer one if not}
```

## Notes
{Caveats, threading considerations, memory ownership, version differences}

## See Also
- [[RelatedFunction.md]] — {how related, when to use instead}
```

### Type 4: concept

Theory, equations, workflows, cross-cutting ideas. Not tied to a single source page.

**File path**: `{product}/concepts/{kebab-case-name}.md`

**Template**:

```markdown
---
title: "{Concept Name}"
product: "{OrcaFlex|OrcFxAPI|both}"
type: concept
topics: [{tags}]
source_pages: [{ALL source-summaries that discuss this concept}]
related_entities: [{entity paths this concept applies to}]
related_concepts: [{prerequisite or follow-on concept paths}]
---
# {Concept Name}

## What It Is
{Start with plain-language explanation. Then technical depth.
 Two audiences: someone new, and someone who needs the details.}

## Why It Matters
{Practical significance — what goes wrong if you get this wrong, what you gain by understanding it}

## Where It Applies
{Which objects, analysis types, scenarios, product areas}

## How It Works
{Technical depth. Preserve all equations as $...$ or $$...$$.
 Use diagrams from assets/ where the source has images that clarify.
 Explain the physical intuition, not just the math.}

## Key Parameters & Tradeoffs
{What you control, what the tradeoffs are, typical values}

## Limitations & Assumptions
{When this model/concept breaks down, what it assumes, edge cases}

## Related
- [[../entities/EntityName.md]] — {connection}
- [[other-concept.md]] — {connection}
```

### Type 5: overview

Topic landing page that organizes a category. Serves as navigation and learning guide.

**File path**: `{product}/_overview.md` (product-level) or `{product}/{category}/_overview.md` (category-level)

**Template**:

```markdown
---
title: "{Area Name}"
product: "{OrcaFlex|OrcFxAPI}"
type: overview
topics: [{tags}]
child_pages: [{ALL pages in this scope}]
---
# {Area Name}

## Scope
{What this area covers, boundaries, what's NOT covered}

## Key Concepts
| Concept | Description |
|---------|-------------|
{Every concept with a one-line description}

## Entity Catalog
| Entity | Type | Description |
|--------|------|-------------|
{All entities in this area}

## Page Listing
{Complete listing of all source-summaries, organized by subtopic groups}

## Learning Path
{Suggested reading order for someone new. Dependencies between topics.}
```

### Type 6: comparison

Side-by-side analysis of alternatives.

**File path**: `{product}/comparisons/{a}-vs-{b}.md`

**Template**:

```markdown
---
title: "{X} vs {Y}"
product: "{OrcaFlex|OrcFxAPI|both}"
type: comparison
entity_a: "{X}"
entity_b: "{Y}"
topics: [{tags}]
source_pages: [{relevant sources}]
---
# {X} vs {Y}

## Quick Summary
{One paragraph: what they are, key distinction}

## When to Use Each
| Scenario | Use {X} | Use {Y} |
|----------|---------|---------|
{Decision table with concrete scenarios}

## Key Differences
| Aspect | {X} | {Y} |
|--------|-----|-----|
{All meaningful differences across all dimensions}

## Performance & Limitations
{Accuracy, speed, applicability tradeoffs}

## Recommendation
{Synthesized guidance — not "it depends" but actual heuristics}
```

## File Naming Conventions

| Page type | Convention | Example |
|-----------|-----------|---------|
| source-summary | `{url-slug}.md` (commas preserved) | `Pythonreference,Model.md` |
| entity | `{PascalCaseName}.md` | `6DBuoy.md`, `OrcaFlexLineObject.md` |
| reference | `{PascalCaseName}.md` | `C_CreateModel.md` |
| concept | `{kebab-case-name}.md` | `wave-loading-theory.md` |
| overview | `_overview.md` | `_overview.md` |
| comparison | `{a}-vs-{b}.md` | `lumped-buoy-vs-spar-buoy.md` |

Never use spaces in filenames. Preserve original casing from source for source-summary slugs.

## Cross-Referencing Rules

**All links use Obsidian wiki link syntax**: `[[path/from/current/dir/to/target.md|display text]]`

**Mandatory cross-references by type**:

| From | To | Rule |
|------|----|------|
| source-summary | entities, concepts | Every entity/concept discussed must be linked inline AND in frontmatter |
| entity | source-summaries | `source_pages` frontmatter must list ALL source-summaries about this entity |
| entity | entities | `related_entities` frontmatter for all connected entities |
| concept | entities | `related_entities` for all entities the concept applies to |
| concept | source-summaries | `source_pages` for all sources that discuss this concept |
| overview | all children | `child_pages` frontmatter must list everything in scope |
| reference | related functions | `related_functions` for functions commonly used together |

**Bidirectionality**: If A links to B, B should link back to A where semantically meaningful. The link graph should be navigable from any direction.

**Cross-product links**: Use `../other-product/...` paths when linking between OrcaFlex and OrcFxAPI namespaces.

**Anchor links**: Use `[[page.md#heading-slug|text]]` for linking to specific sections within a page.

**Broken link avoidance**: Do NOT create wiki links to pages that don't exist yet. If a referenced page hasn't been ingested, note the URL in prose instead.

## MathJax / LaTeX

- Source pages use `$...$` for inline math and `$$...$$` for display math.
- **Preserve verbatim** — copy LaTeX exactly as it appears in source.
- Custom macros (`\urm{}`, `\CD{}`, etc.) are preserved as-is.
- Obsidian with MathJax plugin will render these natively.
- Document any custom macros in `.mathjax-macros.md` if the set grows large.
- LaTeX in tables: markdown tables with inline `$...$` work fine.
- Aligned equations: use `$$...$$` with `\begin{aligned}` etc.

## Ingest Workflow

When ingesting a source page (or batch of pages):

1. **Resolve the source**: Use `data/metadata/{product}/url_index.json` to find the hash filename.
2. **Read the HTML**: Open `data/raw/{product}/pages/{hash}.html`.
3. **Extract metadata**: `<h1>` for title, `<html MadCap:tocPath="...">` for hierarchy.
4. **Extract content**: All `<h2>`/`<h3>`/`<h4>` headings, paragraphs, tables, lists, code blocks, equations.
5. **Extract cross-references**: All `<a href>` links — resolve to wiki paths where pages exist.
6. **Identify entities/concepts**: Note which entities and concepts are discussed (for frontmatter tagging).
7. **Write the page**: Follow the source-summary template exactly. Preserve all content.
8. **Update index.md**: Add entry under correct category with one-line description.
9. **Append to log.md**: Date, action (`ingest`), batch number, files touched, brief note.
10. **Write the file**: Save to correct path under `wiki/{product}/source-summaries/`.

**Batch ingest**: Process up to ~50 pages per session. After each batch, update index.md and log.md. Between batches, entity pages can be synthesized from accumulated source-summaries.

**Idempotency**: Re-running ingest on an already-processed page should update `last_ingested` date and refresh content if source changed, but otherwise be a no-op. Check the hash before re-processing.

## Query Workflow

When asked a question against the wiki:

1. **Search index.md first**: Find the relevant category and candidate pages.
2. **Read candidate pages**: Start with overview pages, then drill into entities and concepts.
3. **Fact-check against source-summaries**: If precision matters, verify claims against source-summary pages.
4. **Cite sources**: In answers, link to the wiki pages that support each claim.
5. **File good answers**: If the answer synthesizes new knowledge, propose filing it as a new concept or comparison page.

## Lint Workflow

Run periodically or on request. Check:

1. **Link resolution**: Every `[[wikilink]]` in every page must resolve to an existing file. Report all broken links.
2. **Page count**: Count source-summaries vs 1,017 target. Report progress.
3. **Frontmatter completeness**: Every page must have all required fields for its type. Report missing fields.
4. **Orphan detection**: Pages not linked from any index.md, overview, entity, or concept page. Report orphans.
5. **Bidirectional links**: For every A→B link, check if B→A exists where semantically appropriate. Report missing backlinks.
6. **Entity coverage**: Every entity mentioned in `entities_referenced` frontmatter of any source-summary should have an entity page (or a TODO). Report gaps.
7. **Staleness**: Any source-summary whose `last_ingested` date is before the source file's modification date may need re-ingesting.
8. **Contradiction detection**: Scan for contradictory claims across pages (e.g., different defaults, conflicting recommendations). Flag for human review.

Append lint results to `log.md` with date and findings.

## Frontmatter Reference

### All pages (required)
```yaml
title: "string"              # Display title
product: "OrcaFlex|OrcFxAPI|both"
type: "source-summary|entity|reference|concept|overview|comparison"
topics: [string, ...]        # For Dataview filtering. Use consistent lowercase tags.
```

### source-summary additional
```yaml
source_url: "https://..."
toc_path: "MadCap Flare TOC path (pipe-separated)"
source_hash: "sha1-filename.html"
entities_referenced: ["EntityName", ...]
concepts_referenced: ["concept-name", ...]
related_pages: ["path/to/page.md", ...]
last_ingested: "YYYY-MM-DD"
```

### entity additional
```yaml
category: "object|struct|class|interface|type"
source_pages: ["path/to/source-summary.md", ...]
related_entities: ["path/to/entity.md", ...]
related_concepts: ["path/to/concept.md", ...]
```

### reference additional
```yaml
language: "C|Python|MATLAB"
signature: "function signature string"
source_pages: ["path/to/source-summary.md", ...]
related_functions: ["path/to/reference.md", ...]
```

### concept additional
```yaml
source_pages: ["path/to/source-summary.md", ...]
related_entities: ["path/to/entity.md", ...]
related_concepts: ["path/to/concept.md", ...]
```

### comparison additional
```yaml
entity_a: "Name"
entity_b: "Name"
source_pages: ["path/to/source-summary.md", ...]
```

### overview additional
```yaml
child_pages: ["path/to/page.md", ...]
```

## Dataview Queries

The frontmatter is designed for Obsidian Dataview. Example queries:

```dataview
TABLE title, last_ingested, source_url
FROM "wiki/orcaflex/source-summaries"
SORT last_ingested DESC
```

```dataview
TABLE title, category, length(source_pages) as Sources
FROM "wiki/orcaflex/entities"
SORT title ASC
```

```dataview
TABLE title, language, signature
FROM "wiki/orcfxapi/c-api"
WHERE type = "reference"
SORT title ASC
```

## index.md Conventions

`index.md` is the content-oriented catalog. Structure:

```markdown
# OrcaFlex Knowledge Base Index

## OrcaFlex — Product Documentation
### Overview
- [[orcaflex/_overview.md|OrcaFlex Overview]] — High-level summary of the product

### Entities (Object Types)
- [[orcaflex/entities/Line.md|Line]] — Flexible line object for risers, moorings, cables
- [[orcaflex/entities/Vessel.md|Vessel]] — Floating vessel with hydrodynamic properties
...

### Concepts (Theory & Workflows)
- [[orcaflex/concepts/wave-loading.md|Wave Loading]] — How waves apply forces to structures
...

### Source Summaries
{Organized by topic group. Every source-summary gets a one-line description.}

## OrcFxAPI — Developer Reference
### Overview
...

### C API Functions
...

### Structs & Types
...

### Python Interface
...

### MATLAB Interface
...

## Synthesis — Cross-Product Knowledge
...
```

Every entry has: a wiki link, a one-line description. No bare links.

## log.md Conventions

`log.md` is chronological and append-only. Each entry starts with a consistent prefix for parseability:

```markdown
# Wiki Log

## [2026-05-05] init | Wiki initialized
- Created directory structure
- Wrote CLAUDE.md schema
- Initialized index.md and log.md

## [2026-05-05] ingest | Batch 1 — OrcaFlex entity pages
- Ingested 25 source-summaries: 6DBuoy (×9), Line (×8), Vessel (×8)
- Updated index.md with entries under OrcaFlex > Source Summaries
- No entities synthesized yet

## [2026-05-05] lint | First lint pass
- Source-summaries: 25/1017
- Broken links: 0
- Orphans: 0
- Frontmatter completeness: 100%
```

Format: `## [YYYY-MM-DD] {action} | {brief heading}`

This makes the log parseable: `grep "^## \[" log.md | tail -5` shows recent activity.

## Quality Standards

1. **Information-complete**: A source-summary should be a complete substitute for the original HTML. No information loss.
2. **Well-linked**: Every page should have multiple inbound and outbound links. No dead ends.
3. **Accurate**: Claims trace back to source-summaries, which trace back to hash files in url_index.json.
4. **Current**: `last_ingested` dates are honest. Re-ingest when sources change.
5. **Consistent**: Every page follows its template. Frontmatter is complete. Naming conventions are followed.
