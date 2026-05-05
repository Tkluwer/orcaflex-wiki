---
title: "Post-processing: Instructions wizard"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Post-processing,Instructionswizard.htm"
toc_path: "Automation|Post-processing"
source_hash: "cc42bc9f5694bf875de9e13d564b21ed70f1f75b.html"
topics: [post-processing, spreadsheet, instructions-wizard, tutorial, interactive-tool]
entities_referenced: [OrcaFlex spreadsheet, Line, Vessel, 6D buoy, Turbine, Constraint, Winch]
concepts_referenced: [post-processing, time-history, range-graph, linked-statistics, spectral-density, data-commands, labels, additional-data, simulation-period, clearance, stress-components, air-gap]
related_pages: ["Post-processing,OrcaFlexspreadsheet.md", "Post-processing,Instructionformat.md", "Post-processing,Pre-definedcommands.md", "Results,Producingresults.md", "Post-processing,Timehistoryandrelatedcommands.md", "Post-processing,Rangegraphcommands.md", "Post-processing,Spectralcommands.md", "Post-processing,Datacommands.md"]
last_ingested: "2026-05-05"
---
# Post-processing: Instructions wizard

## Summary
The instructions wizard is an interactive tool on the OrcaFlex tab of the Excel ribbon that allows users to create OrcaFlex spreadsheet instructions in a guided manner, analogous to the select results form in OrcaFlex itself. The page provides a detailed tutorial walking through adding Load instructions, Time history instructions (including multi-select), setting period and additional data for various object types, and using other command types. The wizard handles labels, sheet names, output cells, and an exclude header text option for results output.

## Key Content

### Overview
The instructions wizard is the equivalent of the select results form in OrcaFlex, found on the OrcaFlex tab of the Excel ribbon.

### Tutorial Steps

**1. Prepare a simulation file and empty spreadsheet**
Create an OrcaFlex spreadsheet and save it in the same directory as the simulation file.

**2. Add a Load instruction**
- Select the first instruction row (row 5) by clicking a cell in it
- Open the instructions wizard and select the **Load** command
- Browse and select the simulation file
- Click "accept and close" to add the instruction

**3. Add results instructions**
- Open the wizard, select **Time history** command
- Select an object (e.g., a line) and a variable (e.g., effective tension)
- Click "accept and go to next" to add and keep the wizard open
- Multiple variables can be added at once using CTRL+click or SHIFT+click in the variables list
- Close the wizard and process all instructions to see results on a "Results" sheet

**4. Setting period and additional data**
- Simulation period can be selected from the period drop-down (whole simulation, build-up, stages, etc.)
- Line results require specifying the position: end A, end B, arc length, node number, etc.
- Additional data fields appear contextually when selecting certain variable types

**5. Extra data items for specific results**
The wizard provides additional fields for:
- Clearance results: clearance line
- Stress component results for lines: cross sectional position (R and Theta)
- Environment results: position coordinates and disturbance vessel
- Vessel, 6D buoy, constraint, turbine results: position at which results are reported
- Wing results for 6D buoys: wing name
- Vessel and 6D buoy support results: support index, supported line name
- Vessel and 6D buoy Morison element results: element index, segment arc length
- Air gap results: vessel relative reporting position, sea surface scaling factor
- Winch results: connection point number

**6. Other commands**
The wizard supports: Range graph, Linked statistics, Sample times, Spectral density, Min, Max, Mean, Standard deviation, Get data, Set data, Select

**7. Labels section**
- **Sheet name**, **label cell**, **label**, and **output cell** are controlled from the labels section
- **Overwrite** option: if checked, wizard values overwrite existing columns
- Labels can use auto-generated default text or custom text
- Label cell and output cell values auto-increment; can be manually edited on the sheet

**8. Exclude header text**
Some results (range graphs, linked statistics, spectral density, etc.) produce output with column headers. The "exclude header text" checkbox suppresses these headers when undesirable.

## Cross-References
- [[Post-processing,OrcaFlexspreadsheet.md|OrcaFlex spreadsheet]]
- [[Post-processing,Instructionformat.md|Instruction format]] -- column structure
- [[Post-processing,Pre-definedcommands.md|Pre-defined commands]]
- [[Results,Producingresults.md|Producing results]] -- the equivalent OrcaFlex form
- [[Post-processing,Timehistoryandrelatedcommands.md|Time history commands]]
- [[Post-processing,Rangegraphcommands.md|Range graph commands]]
- [[Post-processing,Spectralcommands.md|Spectral commands]]
- [[Post-processing,Datacommands.md|Data commands]]
