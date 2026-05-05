---
title: "Vessel data: Properties report"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseldata,Propertiesreport.htm"
toc_path: "Modelling, data and results|Vessels|Vessel data"
source_hash: "594f57f3328d62ed65db42b96da8b8e2876e2785.html"
topics: [vessel, properties report, statics, accuracy, length, wave direction]
entities_referenced: [Vessel]
concepts_referenced: [vessel length, wave direction, statics analysis, equilibrium, out-of-balance load, statics accuracy, characteristic force, characteristic moment, whole system statics tolerance, Froude scaling]
related_pages: [Vesseldata.md, Dataforms.md, Directionconventions.md, Environment,Wavedata.md, Vesseldata,Calculationdata.md, Buoyandvesselstatics.md, Generaldata,Statics.md, Allobjectsdataform.md]
last_ingested: "2026-05-05"
---
# Vessel data: Properties report

## Summary
This page describes the vessel properties report, available from the popup menu on the vessel data form. It reports the vessel length, the relative wave direction, and (if the vessel is included in statics) the statics force accuracy and statics moment accuracy. The accuracies are used to determine when a static equilibrium position has been found.

## Key Content

### Length
The length of the vessel.

### Wave direction relative to vessel
The relative wave direction. If there is more than one wave train then the direction of the first wave train is used.

### Statics force accuracy, statics moment accuracy
These are only reported if the vessel is included in statics.

The static analysis searches for an equilibrium position for the vessel -- that is, a position for which the resultant force and moment on the vessel is zero. We refer to the resultant force and moment as the out-of-balance load. Because computers have limited numerical precision the static analysis cannot always find a configuration where the out-of-balance load is exactly zero. OrcaFlex accepts a position as a static equilibrium position if the largest out-of-balance load component is less than the statics accuracy.

The statics force accuracy is $$\textit{tol} \times |\vec{f}_\textrm{char}|$$ and the statics moment accuracy $$\textit{tol} \times |\vec{m}_\textrm{char}|$$, where $$\textit{tol}$$ is the whole system statics tolerance and the characteristic force, $$\vec{f}_\textrm{char}$$, and characteristic moment, $$\vec{m}_\textrm{char}$$, are calculated internally based on the forces and moments applied by coupled objects.

Reducing the tolerance value will give a more accurate static equilibrium position, but will take more iterations. OrcaFlex may not be able to achieve the tolerance specified if it is too small, since the computer has finite numerical precision.

## Cross-References
- [[Vesseldata.md]] -- vessel data form
- [[Dataforms.md]] -- data form popup menu
- [[Directionconventions.md]] -- relative wave direction definition
- [[Environment,Wavedata.md]] -- wave train definitions
- [[Vesseldata,Calculationdata.md]] -- included in statics option
- [[Buoyandvesselstatics.md]] -- static analysis for buoys and vessels
- [[Generaldata,Statics.md]] -- whole system statics tolerance
- [[Allobjectsdataform.md]] -- characteristic scales
