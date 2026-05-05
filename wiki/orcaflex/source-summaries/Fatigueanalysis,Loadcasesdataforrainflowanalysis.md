---
title: "Fatigue analysis: Load cases data for rainflow analysis"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Fatigueanalysis,Loadcasesdataforrainflowanalysis.htm"
toc_path: "Fatigue analysis"
source_hash: "c8fb59bc5942edeb94da92ef6ec7f22551d6248d.html"
topics: ["fatigue analysis", "load cases", "rainflow analysis", "simulation file", "line name", "exposure time"]
entities_referenced: ["Line"]
concepts_referenced: ["rainflow analysis", "load cases", "exposure time", "simulation period"]
related_pages: ["Fatigueanalysis,Introduction.md", "Fatigueanalysis,Data.md", "Fatigueanalysis,Howdamageiscalculated.md", "Fatigueanalysis,Resultsfordamagebasedmethods.md", "Relativepaths.md"]
last_ingested: "2026-05-05"
---
# Fatigue analysis: Load cases data for rainflow analysis

## Summary
This page defines the data fields required for each load case in a rainflow fatigue analysis: the simulation file name, the line name within that file, the simulation period defining the load case, and the exposure time. It includes a key note that the named line must represent the same physical line with the same discretisation in all load cases.

## Key Content

### Simulation file name
The name of the simulation file which represents the load case, either the full path or a relative path.

### Line name
The name of the line, in the load case simulation file, to be analysed.

**Note:** The line name will usually be the same in all load cases (though this is not necessary). The named lines in the various load cases must, of course, all represent the same physical line and use the same discretisation in the areas being analysed.

### Simulation period
The period of the pre-run simulation file that defines the load case.

### Exposure time
The total time the system is exposed to this load case.

## Cross-References
- [[Fatigueanalysis,Introduction.md|Fatigue analysis: Introduction]] -- load case concept and exposure
- [[Fatigueanalysis,Data.md|Data]] -- rainflow analysis type
- [[Fatigueanalysis,Howdamageiscalculated.md|How damage is calculated]]
- [[Fatigueanalysis,Resultsfordamagebasedmethods.md|Results for damage based methods]]
- [[Relativepaths.md|Relative paths]]
