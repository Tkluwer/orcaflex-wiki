---
title: "Fatigue analysis: Load cases data for regular analysis"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Fatigueanalysis,Loadcasesdataforregularanalysis.htm"
toc_path: "Fatigue analysis"
source_hash: "7ddf67d166d5ace8087bf1202d8f97393bfed608.html"
topics: ["fatigue analysis", "load cases", "regular analysis", "simulation file", "line name", "number of cycles"]
entities_referenced: ["Line"]
concepts_referenced: ["regular wave analysis", "load cases", "number of cycles", "regular wave", "exposure"]
related_pages: ["Fatigueanalysis,Introduction.md", "Fatigueanalysis,Data.md", "Fatigueanalysis,Howdamageiscalculated.md", "Fatigueanalysis,Resultsfordamagebasedmethods.md", "Relativepaths.md"]
last_ingested: "2026-05-05"
---
# Fatigue analysis: Load cases data for regular analysis

## Summary
This page defines the data fields for each load case in a regular wave fatigue analysis: the simulation file name, the line name within that file, and the number of wave cycles that the line will experience. A note clarifies that the same physical line with identical discretisation must be used across load cases.

## Key Content

### Simulation file name
The name of the simulation file which represents the load case, either the full path or a relative path.

### Line name
The name of the line, in the load case simulation file, to be analysed.

**Note:** The line name will usually be the same in all load cases (though this is not necessary). The named lines in the various load cases must, of course, all represent the same physical line and use the same discretisation in the areas being analysed.

### Number of cycles
The number of wave cycles, of this particular set of load conditions, that the line will experience.

## Cross-References
- [[Fatigueanalysis,Introduction.md|Fatigue analysis: Introduction]] -- load case concept and exposure for regular analysis
- [[Fatigueanalysis,Data.md|Data]] -- regular analysis type
- [[Fatigueanalysis,Howdamageiscalculated.md|How damage is calculated]] -- regular analysis damage summation
- [[Fatigueanalysis,Resultsfordamagebasedmethods.md|Results for damage based methods]]
- [[Relativepaths.md|Relative paths]]
