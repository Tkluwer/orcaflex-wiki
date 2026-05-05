---
title: "Batch script: Automating script generation"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Batchscript,Automatingscriptgeneration.htm"
toc_path: "Automation|Batch script"
source_hash: "b98caf30b428e18922a3630f2ca0786bc7ed0bfc.html"
topics: [automation, batch-script, script-generation, spreadsheet, legacy]
entities_referenced: [OrcaFlex spreadsheet, Batch script]
concepts_referenced: [batch-script, script-generation, pre-processing, variation-models, text-data-files, distributed-orcaflex]
related_pages: ["Batchscript,Introduction.md", "Post-processing,OrcaFlexspreadsheet.md", "Textdatafiles,Automatinggeneration.md", "Batchscript,Scriptcommands.md", "Batchscript,Scriptsyntax.md", "Variationmodels.md", "DistributedOrcaFlex.md", "Textdatafiles.md"]
last_ingested: "2026-05-05"
---
# Batch script: Automating script generation

## Summary
This page describes how the OrcaFlex spreadsheet can automatically generate batch script files for regular sets of cases, using the pre-processing worksheet's script table. The feature is maintained solely for historical reasons: the preferred modern approach is to use text data files (variation models). The page explains the script table structure (title rows, header rows, and case rows), how columns map to script commands, and the save/run workflow options.

## Key Content

**Warning:** Support for batch script is maintained solely for historical reasons. The preferred way to specify variations on a base data file is to use text data files, specifically variation models. The OrcaFlex spreadsheet offers a facility to generate these text data files.

### Script Table Structure

The OrcaFlex spreadsheet's pre-processing worksheet contains a script table facility. To use it, select the **script table** cell, then click **create batch scripts** on the OrcaFlex tab of the Excel ribbon.

The batch script file name is specified in the cell next to the script table cell. It is relative to the directory containing the spreadsheet.

Below the script table cell is a table defining the script, consisting of 3 sections:

1. **Title rows** (green background): Only the first column is used; contents are copied directly to the script. Can contain comments or other script commands. End at the first row with a blank cell in column 1.

2. **Header rows** (blue background): Define the script commands for each column. The last header row is the next row with a comment command (starting with "//") in the first column.

3. **Case rows**: One row per case. Cells are processed left to right, then down. If a cell is empty, no script commands are generated for that column. If non-empty, all header row commands in that column are written with the cell's value appended to the last header row command. Different columns set data values for various cases; a blank value leaves the data item unchanged from the previous case. End at the next row with a blank cell in column 1.

Additional notes:
- Extra columns can be added or removed from the table.
- The table can be arranged with transposed rows and columns using the keyword **script table row**. An example is in the default OrcaFlex spreadsheet template.

### Example
An example table loads a base case from "Base Case.dat" (relative to the spreadsheet directory) and produces four cases with current values of 0.5 and 0.8 and line lengths of 100 and 120.

**Notes:**
- The cell containing the base case file name has the file name surrounded by quotes because it contains a space. Quotes are not needed for file names without spaces.
- The generated script adheres to the formatting specified in the Excel cells (e.g., 1 decimal place formatting produces 1 decimal place in the script).

### Generating the Script

1. Select the cell containing the text **script table**.
2. Click **create batch scripts** on the OrcaFlex tab of the Excel ribbon.
3. A window displays the generated script (not yet saved). You can check and modify the script file name at this point.
4. If there is a problem, click **close** and correct the script table.

### Save/run Buttons

**Save button**: Saves the script file.

**Save and run button**: Saves the script file and then processes it. If the script has RunStatics/RunDynamics commands, OrcaFlex is loaded and the script is processed by the standard batch form. Otherwise, processing occurs within Excel with progress reported on the status bar.

**Save, run and submit button**: Saves the script, processes it within Excel, and submits each saved data file to Distributed OrcaFlex for running. Only available if Distributed OrcaFlex is installed AND the script contains no RunStatics/RunDynamics commands.

### Multiple Script Tables
Multiple script tables can exist within a workbook. To create all batch scripts in one operation, select all script tables and then click **create batch scripts** on the OrcaFlex tab.

## Cross-References
- [[Batchscript,Introduction.md|Batch script: Introduction]] -- what script files are
- [[Post-processing,OrcaFlexspreadsheet.md|OrcaFlex spreadsheet]] -- the spreadsheet hosting this facility
- [[Textdatafiles,Automatinggeneration.md|Automating text data file generation]] -- the preferred modern approach
- [[Batchscript,Scriptcommands.md|Script commands]] -- RunStatics/RunDynamics commands
- [[Batchscript,Scriptsyntax.md|Script syntax]] -- quoting rules for file names with spaces
- [[Variationmodels.md|Variation models]] -- the preferred modern approach
- [[Textdatafiles.md|Text data files]] -- the preferred modern file format
- [[DistributedOrcaFlex.md|Distributed OrcaFlex]]
