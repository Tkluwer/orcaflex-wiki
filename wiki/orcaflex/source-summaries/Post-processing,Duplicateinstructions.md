---
title: "Post-processing: Duplicate instructions"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Post-processing,Duplicateinstructions.htm"
toc_path: "Automation|Post-processing"
source_hash: "9992b137187e9997d28393f2a91698b30426fa20.html"
topics: [post-processing, spreadsheet, duplicate-instructions, load-cases, automation]
entities_referenced: [OrcaFlex spreadsheet, Batch script]
concepts_referenced: [post-processing, load-cases, instruction-duplication, batch-script, spreadsheet-automation]
related_pages: ["Post-processing,OrcaFlexspreadsheet.md", "Post-processing,Instructionformat.md", "Post-processing,Instructionswizard.md", "Batchscript,Introduction.md"]
last_ingested: "2026-05-05"
---
# Post-processing: Duplicate instructions

## Summary
The duplicate instructions form automates the process of creating OrcaFlex spreadsheet instructions for multiple load cases. After building instructions for a single load case, users can duplicate them for all other load cases, either from a batch script file (strongly recommended for QA) or from individually specified files. Results can be placed on separate sheets (named by load case or index) or on a single sheet with configurable offset spacing.

## Key Content

### Purpose
When analysing multiple load cases with the same set of results to extract, the duplicate instructions form automates generating identical instructions for each load case. It is found on the OrcaFlex tab of the Excel ribbon.

### File Selection Method
**From script file** (strongly recommended): Specify a batch script file. A duplicate set is generated for each file written by the script. Script files make QA much more manageable.

**Specified files**: Specify each load case file directly.

**Convert file extensions to `.sim`**: Converts all file names for duplicated Load instructions to `.sim` extension regardless of the specified file extensions. Useful for preparing post-processing instructions before simulation files exist.

### Duplication Method
**Different sheets**: Each load case results appear on a separate sheet. Sheet names are based on either:
- **Load case**: Sheet names derived from load case file names
- **Index**: Sheets named 1, 2, 3, etc.
- An optional **sheet base name** prefix

**Single sheet**: All results on one sheet. Requires specifying row and column offsets to prevent overwriting. When the first load case uses 20 rows, a row offset of 22 (allowing 2 blank rows) is typical. Option to **duplicate labels** -- when checked, labels are duplicated with offsets; when unchecked, no labels are duplicated, allowing results from multiple load cases on a single sheet with one set of labels.

### Workflow
1. Click **duplicate** to generate the instructions
2. To add more instructions later: delete all rows except the first load case, add new instructions, and re-duplicate

## Cross-References
- [[Post-processing,OrcaFlexspreadsheet.md|OrcaFlex spreadsheet]] -- the OrcaFlex tab
- [[Post-processing,Instructionformat.md|Instruction format]] -- sheet name column behaviour
- [[Post-processing,Instructionswizard.md|Instructions wizard]]
- [[Batchscript,Introduction.md|Batch script]] -- script files for file selection
