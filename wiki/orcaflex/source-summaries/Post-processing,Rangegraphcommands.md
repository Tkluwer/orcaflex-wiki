---
title: "Post-processing: Range graph commands"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Post-processing,Rangegraphcommands.htm"
toc_path: "Automation|Post-processing"
source_hash: "1888e92c57b0d6cd59ef0f72796467cfe09015fe.html"
topics: [post-processing, spreadsheet, range-graphs, statistics, line-results, turbine-results]
entities_referenced: [OrcaFlex spreadsheet, Line, Turbine blade]
concepts_referenced: [range-graph, post-processing, arc-length, statistics, static-configuration, frequency-domain]
related_pages: ["Post-processing,OrcaFlexspreadsheet.md", "Post-processing,Instructionformat.md", "Post-processing,Instructionswizard.md", "Results,Rangegraphs.md"]
last_ingested: "2026-05-05"
---
# Post-processing: Range graph commands

## Summary
This page documents the four range graph commands available in the OrcaFlex spreadsheet: Range graph (7-column table of spatial statistics), Range graph summary (overall min/max with arc length location), Range graph min, and Range graph max. These commands apply to line and turbine blade results. The page explains how to specify the simulation period, arc length ranges, section numbers, and column subsets.

## Key Content

### Range graph, Range graph summary, Range graph min, Range graph max
These commands apply to line and turbine blade results for the specified variable, outputting range graph tables.

**Range graph**: Produces a table of 7 columns: arc length, minimum, maximum, mean, standard deviation, upper limit, lower limit. One row per point on the line/blade, containing statistics of values at that point during the specified simulation period.

A subset of columns can be output by listing required columns in the additional data column (most easily done with the instructions wizard).

**Range graph summary**: Two rows (overall minimum, overall maximum), each with 4 cells: two label cells, the overall extreme value, and the arc length where it occurred.

**Range graph min** and **Range graph max**: Output just the overall minimum or maximum value respectively.

### Simulation Period
- For simulation files: specify the period in the simulation period column
- For data files: leave the period column blank (results reported for static configuration)
- For frequency domain simulations: output is calculated from synthesized time history results, requiring a specified period

### Arc Length Filtering
If the additional data column is left blank, results apply to the whole line or blade.

Arc length range filtering:
- Range: `20 to 50` (includes points within that range)
- Less than: `<35` (all arc lengths less than 35)
- Greater than: `>60` (all arc lengths greater than 60)

Units must match the OrcaFlex simulation file units.

A section number can alternatively be specified to restrict results to that section.

## Cross-References
- [[Post-processing,OrcaFlexspreadsheet.md|OrcaFlex spreadsheet]]
- [[Post-processing,Instructionformat.md|Instruction format]] -- additional data and period columns
- [[Post-processing,Instructionswizard.md|Instructions wizard]]
- [[Results,Rangegraphs.md|Range graphs]] -- range graph results in OrcaFlex
