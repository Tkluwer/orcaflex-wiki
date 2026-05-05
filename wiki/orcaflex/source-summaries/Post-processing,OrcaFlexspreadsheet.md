---
title: "Post-processing: OrcaFlex spreadsheet"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Post-processing,OrcaFlexspreadsheet.htm"
toc_path: "Automation|Post-processing"
source_hash: "d20d41fa9370b8b846b15ccf820246a218982ffb.html"
topics: [post-processing, spreadsheet, Excel, automation, instructions, VBA]
entities_referenced: [OrcaFlex spreadsheet]
concepts_referenced: [post-processing, instructions-table, processing-options, multi-threading, spreadsheet-add-in, VBA-automation, contains-dependencies, batch-processing]
related_pages: ["Post-processing,Introduction.md", "Post-processing,Instructionformat.md", "Post-processing,Instructionswizard.md", "Post-processing,Duplicateinstructions.md", "Post-processing,Pre-definedcommands.md", "Batchscript,Automatingscriptgeneration.md", "Textdatafiles,Automatinggeneration.md", "Automation,Batchprocessing.md"]
last_ingested: "2026-05-05"
---
# Post-processing: OrcaFlex spreadsheet

## Summary
This page provides the comprehensive reference for the OrcaFlex spreadsheet -- an Excel add-in that automates results and data extraction from OrcaFlex files into Excel. It describes the instructions table structure (columns A-I spanning labels, commands, and results output), the OrcaFlex ribbon integration for processing instructions, processing options (dependency tracking, error handling, thread count), VBA automation methods, and troubleshooting for re-enabling the add-in after Excel crashes across Excel versions 2003 through 2013+.

## Key Content

### Purpose
The OrcaFlex spreadsheet enables automated extraction of results and data from OrcaFlex files into Excel. It also provides facilities for automating production of batch script files and text data files.

### Tools
- **Instructions wizard**: Interactive instruction building
- **Duplicate instructions form**: Automation for multiple load cases

### Instructions Table Structure
Each row is a separate instruction with 3 sections:

1. **Column A (Sheet name)**: The Excel worksheet for output
2. **Columns B-C (Label cell, Label)**: A label written to the sheet in the specified cell
3. **Columns D-I (Output cell, Command, Object name, Additional data, Simulation period, Variable)**: Results or data output

Sections 2 and 3 can be completed independently -- an instruction can just write a label or just write results.

**Table end**: Marked by the first row with blank label cell, label, AND command columns. You cannot have a blank row in the middle of the table. The first instruction is assumed to be row 5 -- do not insert or delete rows above this.

**Formatting is ignored**, so bold, italic, colour, etc. can make the sheets easier to read. Hidden rows are not processed, allowing instructions to be effectively disabled during development.

**Warning:** Do not change rows 3 and 4 of an instructions table, as these identify it as an instructions table.

### OrcaFlex Tab (Excel Ribbon)

**Process all instructions**: Runs all instructions. If the current sheet is not an instructions sheet and multiple instructions sheets exist, you are asked to select which one to process.

**Process selected instructions**: Processes only the instructions in the currently selected cell(s).

### Spreadsheet Processing Options
Accessed via the **processing options** ribbon button:

**Contains dependencies**: If an instruction depends on the result of a previous instruction (cell references earlier output), this MUST be checked. The whole sheet is processed row by row, top to bottom, using a single thread. If unchecked, instruction order is undefined and multiple rows may be processed simultaneously by multiple threads.

**Ignore errors** (only when contains dependencies is checked): Errors are collated and reported after completion rather than interrupting processing.

**Thread count**: Limits cores used, reducing impact on computer responsiveness. Default uses all available cores. Only available when contains dependencies is unchecked.

**Note:** When processed in an OrcaFlex batch, all option settings are ignored except "contains dependencies". Errors are always ignored until completion, and thread count is controlled by OrcaFlex.

### VBA Automation
Post-processing can be invoked from VBA:

```
Dim module as Object
Set module = Application.COMAddIns.Item("PostProcessing.OrcaFlexSpreadsheet").Object
module.ProcessAll
```

For process selected:
```
module.ProcessSelected
```

Processing options properties:
```
module.ContainsDependencies = True
module.IgnoreErrors = False
module.ThreadCount = 4
```

### Re-enabling the Add-in After Excel Crashes

**Excel 2003**: Help > About Microsoft Office Excel > Disabled Items > Select OrcaFlex spreadsheet > Enable > Restart Excel (some cases require reboot).

**Excel 2007 or greater**: Excel Options > Add-ins > Manage: Disabled Items > Go > Select OrcaFlex spreadsheet > Enable > Restart Excel.

**Excel 2013 or greater (hard-disabled)**: May also require registry setting check:
- Key: `HKEY_CURRENT_USER\Software\Microsoft\Office\Excel\AddIns\PostProcessing.OrcaFlexSpreadsheet`
- Setting: `LoadBehavior` (DWORD) should be `3` (load on start up)
- Sometimes under `HKEY_LOCAL_MACHINE` instead of `HKEY_CURRENT_USER`
- Ensure Excel is not running before modifying

**Soft-disabled (Excel 2007+)**: Excel Options > Add-ins > Manage: COM Add-ins > Go > Check OrcaFlex spreadsheet > OK > Restart Excel.

## Cross-References
- [[Post-processing,Introduction.md|Post-processing: Introduction]] -- creating spreadsheets from template
- [[Post-processing,Instructionformat.md|Instruction format]] -- detailed column definitions
- [[Post-processing,Instructionswizard.md|Instructions wizard]]
- [[Post-processing,Duplicateinstructions.md|Duplicate instructions]]
- [[Post-processing,Pre-definedcommands.md|Pre-defined commands]]
- [[Batchscript,Automatingscriptgeneration.md|Automating script generation]]
- [[Textdatafiles,Automatinggeneration.md|Automating text data file generation]]
- [[Automation,Batchprocessing.md|Batch processing]] -- batch mode processing options behaviour
