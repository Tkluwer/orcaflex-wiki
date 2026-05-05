---
title: "Post-processing: Instruction format"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Post-processing,Instructionformat.htm"
toc_path: "Automation|Post-processing"
source_hash: "82ab9d5d4bac37d8a5b8ca29ee9aadb9a59b5ce8.html"
topics: [post-processing, spreadsheet, instruction-format, reference, columns]
entities_referenced: [OrcaFlex spreadsheet, Environment, Vessel, 6D buoy, Winch, Line, Turbine, Blade]
concepts_referenced: [post-processing, instruction-format, simulation-period, additional-data, variable-names, results-extraction, external-functions]
related_pages: ["Post-processing,OrcaFlexspreadsheet.md", "Post-processing,Instructionswizard.md", "Post-processing,Pre-definedcommands.md", "Post-processing,Rangegraphcommands.md", "Post-processing,Timehistoryandrelatedcommands.md", "Post-processing,Frequencydomaincommands.md", "Post-processing,Basiccommands.md", "Post-processing,Datacommands.md"]
last_ingested: "2026-05-05"
---
# Post-processing: Instruction format

## Summary
This page defines the column structure of instructions in the OrcaFlex spreadsheet. Each instruction consists of 9 cells across columns A through I: Sheet name, Label cell, Label, Output cell, Command, Object name, Additional data, Simulation period, and Variable. The page explains each column's purpose and the syntax for specifying positions on lines, turbine blades, and other objects. It also covers additional data formats for various result types including environmental coordinates, vessel local points, Morison elements, support indices, range arc lengths, Rayleigh extremes parameters, cycle histogram bin sizes, and external result text.

## Key Content

The easiest way to learn about instruction format is by using the instructions wizard, which creates instructions interactively.

### Sheet Name (Column A)
The name of the worksheet where cells are written. If the worksheet exists, specified label and output cells are overwritten; other cells are unchanged. If no sheet exists, one is created.

### Label Cell (Column B)
The cell in the sheet name worksheet to which the label (if non-empty) will be written.

### Label (Column C)
The text written to the label cell. Can be empty (label cell ignored).

### Output Cell (Column D)
The cell in the sheet name worksheet where results/data are written. For multi-value output (e.g., time histories), this specifies the top-left cell of the output block. Can be specified directly (e.g., B7) or indirectly using Excel formulae.

### Command (Column E)
Either one of the pre-defined commands or empty. If empty, the output cell is ignored and only the label is output.

### Object Name (Column F)
The name of the OrcaFlex object whose results/data are output.

### Additional Data (Column G)
Context-dependent column varying by object type:

**Environment**: Global X;Y;Z coordinates of the point for results. Separated by `;`. If no point specified, (0,0,0) assumed. Disturbance vessel specified after coordinates: `0;0;0; DisturbanceVesselName=Vessel1`.

**Vessel**: Local x;y;z coordinates for results. Leave blank for vessel origin.

**6D buoy**: Wing name if requesting wing results, or local x;y;z buoy coordinates. Leave blank for buoy origin.

**Vessel and 6D buoy supports**: `SupportIndex=3` or `SupportIndex=4; SupportedLineName=Line1`.

**Vessel and 6D buoy Morison elements**: `ElementIndex=2` or `ElementIndex=1; Arclength 25.0`.

**Winch**: Winch connection number.

**Line**: Position on the line specified by:
- Arc length: `Arclength 25.0`
- Node number: `Node 4`
- Line end: `End A`, `End B`, `A`, `B`
- Touchdown: `Touchdown`
- Stress results additionally require cross-section position: `Inner`, `Outer`, `Mid`, `SpecifiedR 0.2`, `Theta 270.0`. Must specify arc length + R + Theta separated by `;`, e.g. `Arclength 20.0; Inner; Theta 270.0`.
- Clearance results can specify an optional other line: `Arclength 35; Line2`, `Node 4; Riser`, `End B; Hose`. Without another line, clearances to ALL other lines are reported.

Results are given for the nearest appropriate result point.

**Turbine**: Local x;y;z coordinates, blank for origin.

**Turbine blade**: Blade index (`BladeIndex=1`). For position-dependent results: arc length or end (`Arclength 25.0`, `End A`). Combined: `BladeIndex=2; End A`, `BladeIndex=1; Arclength 25.0`.

**Range graph commands**: Arc length range, e.g., `20 to 50`, `<35`, `>60`.

**Rayleigh extremes**: Parameters: `StormDuration=3; RiskFactor=1; ExtremesToAnalyse=Upper tail`.

**Frequency domain instructions**: Storm duration for most probable maximum.

**Cycle histogram**: Bin size and reporting format: `BinSize=1.25; BinY=Percent`.

**Duplicate sheet**: Source worksheet name.

**Clear**: Cell range to clear. Empty = entire sheet.

**External result text**: `externalResultText=your text` for externally calculated results.

### Simulation Period (Column H)
The period of simulation for results. Options:
- **Whole simulation**
- **Latest wave**
- **Static state** (single value at the start of simulation)
- **Build up**
- **Stage number** (0 = build-up, 1 = stage 1, etc.)
- **Specified Period**: `$t_1 \text{ to } t_2$` where times are numeric, with `~` meaning simulation start/end. Example: `20 to 30`, `-12.5 to +35.7`. For restart parent models: `$t_1 \text{ to } t_2 \text{ collated}$`.
- A single time point can be specified: `27.4 to 27.4` gives results at the nearest log sample.

Leave blank for data commands and for static state results using Static Result and range graph commands. For synthesized time history in frequency domain, there is no simulation start/end time to limit the period.

### Variable (Column I)
- **Results commands**: Same name as used in OrcaFlex (e.g., `effective tension`, `curvature`, `surge`)
- **Get data**: Data name of the data item
- **Set data**: `name = value` format
- **Select**: The wave train, draught, RAO direction, or QTF direction name

## Cross-References
- [[Post-processing,OrcaFlexspreadsheet.md|OrcaFlex spreadsheet]]
- [[Post-processing,Instructionswizard.md|Instructions wizard]]
- [[Post-processing,Pre-definedcommands.md|Pre-defined commands]]
- [[Post-processing,Rangegraphcommands.md|Range graph commands]]
- [[Post-processing,Timehistoryandrelatedcommands.md|Time history commands]]
- [[Post-processing,Frequencydomaincommands.md|Frequency domain commands]]
- [[Post-processing,Basiccommands.md|Basic commands]]
- [[Post-processing,Datacommands.md|Data commands]]
- [[Lineresults.md|Line results]] -- result points, cross-section positions, clearance
- [[Externalfunctions.md|External functions]]
- [[Batchscript,Obtainingdatanames.md|Obtaining data names]]
