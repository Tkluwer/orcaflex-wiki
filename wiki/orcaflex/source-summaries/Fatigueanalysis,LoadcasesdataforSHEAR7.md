---
title: "Fatigue analysis: Load cases data for SHEAR7"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Fatigueanalysis,LoadcasesdataforSHEAR7.htm"
toc_path: "Fatigue analysis"
source_hash: "ebd5e0177a0e19043821bd58da029b976a9c207d.html"
topics: ["fatigue analysis", "load cases", "SHEAR7", "VIV", "damage rate", "exposure time"]
entities_referenced: ["Line"]
concepts_referenced: ["SHEAR7 fatigue", "SHEAR7 .plt files", "damage rate", "exposure time", "VIV"]
related_pages: ["Fatigueanalysis,Introduction.md", "Fatigueanalysis,Data.md", "Fatigueanalysis,Howdamageiscalculated.md", "Fatigueanalysis,Resultsfordamagebasedmethods.md", "SHEAR7.md", "Relativepaths.md"]
last_ingested: "2026-05-05"
---
# Fatigue analysis: Load cases data for SHEAR7

## Summary
This page specifies the data fields for SHEAR7 fatigue load cases: the SHEAR7 `.plt` output file name and the exposure time. Unlike other fatigue methods, damage is calculated externally by SHEAR7 and OrcaFlex multiplies the damage rate from the `.plt` file by the exposure time to produce the load case damage.

## Key Content

### Load case file name
The name of the SHEAR7 `.plt` output file which represents the load case, either the full path or a relative path.

### Exposure time
The total time the system is exposed to this load case. The damage for the load case is calculated by multiplying the exposure time by the damage rate read from the load case `.plt` file.

## Cross-References
- [[Fatigueanalysis,Introduction.md|Fatigue analysis: Introduction]] -- SHEAR7 load case generation
- [[Fatigueanalysis,Data.md|Data]] -- SHEAR7 damage calculation method
- [[Fatigueanalysis,Howdamageiscalculated.md|How damage is calculated]] -- SHEAR7 damage calculation
- [[Fatigueanalysis,Resultsfordamagebasedmethods.md|Results for damage based methods]]
- [[SHEAR7.md|SHEAR7 interface]] -- generating .plt files
- [[Relativepaths.md|Relative paths]]
