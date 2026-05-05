---
title: "Post-processing: Data commands"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Post-processing,Datacommands.htm"
toc_path: "Automation|Post-processing"
source_hash: "e6ddb681a89529c543117742f4b21de27cdfd57a.html"
topics: [post-processing, spreadsheet, data-commands, get-data, set-data, select]
entities_referenced: [OrcaFlex spreadsheet, Wave train, Vessel type, RAO]
concepts_referenced: [post-processing, data-names, object-selection, table-indices, object-tags, code-checks]
related_pages: ["Post-processing,Instructionformat.md", "Batchscript,Obtainingdatanames.md", "Batchscript,Scriptcommands.md", "Post-processing,OrcaFlexspreadsheet.md"]
last_ingested: "2026-05-05"
---
# Post-processing: Data commands

## Summary
This page documents the data manipulation commands available in the OrcaFlex spreadsheet: Get data (output the value of a data item), Set data (modify data values), and Select (choose specific sub-objects like wave trains, draughts, and RAO types/directions before using Get data). The Select command is necessary for certain data items that are scoped under parent objects, and the page provides detailed table examples for wave train, draught, RAO type, and direction selection.

## Key Content

### Get data
Outputs the value of a data item. The model object is given in the **object name** column, and the data item in the **variable** column. The data item is specified by its data name (found via F7 on the data form).

For table data, the row number follows the data name enclosed in square or round brackets (1-based). Example: `NumberOfSegments[3]` for the number of segments in the 3rd section.

Object tags can be obtained with `Tags[Name]` where `Name` is the tag name.

### Set data
Modifies data values. Has no output, so sheet name, label cell, label, and output cell columns are not used. The **variable** column must be `name = value` where name is the data name and value is the new value.

**Note:** There are only limited scenarios where modifying data during post-processing is desirable. Most OrcaFlex data are inputs to the calculation and cannot be modified during post-processing. However, some data used solely for post-processing can be modified, such as stress loading factors and code checks data.

### Select
Some objects require special Select commands before certain data items can be output. Examples:

| Command | Object name | Variable |
|---------|-------------|----------|
| Select WaveTrain | Environment | Wave2 |
| Get Data | Environment | WaveTrainType |
| Select Draught | VType1 | Draught3 |
| Get Data | VType1 | CurrentCoeffSurgeArea |
| Select RAOs | VType1 | Displacement |
| Select Direction | VType1 | 30 |
| Get Data | VType1 | RAOSwayAmplitude[3] |
| Select RAOs | VType1 | QTF |
| Select Direction | VType1 | 45 |
| Get Data | VType1 | RAOSurgeAmplitude[6] |

**Notes:**
- Select commands must be issued before Get data commands.
- Select commands are only needed for certain data items. For example, sea density does not depend on wave train so does not need a Select WaveTrain command.

## Cross-References
- [[Post-processing,Instructionformat.md|Instruction format]] -- column structure for these commands
- [[Batchscript,Obtainingdatanames.md|Obtaining data names]] -- F7 for data names
- [[Batchscript,Scriptcommands.md|Script commands]] -- assignment syntax with indices
- [[Post-processing,OrcaFlexspreadsheet.md|OrcaFlex spreadsheet]]
- [[Objecttags.md|Object tags]]
- [[Codechecks.md|Code checks]]
