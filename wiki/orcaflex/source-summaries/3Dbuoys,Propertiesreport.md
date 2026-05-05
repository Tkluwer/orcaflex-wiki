---
title: "3D buoys: Properties report"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/3Dbuoys,Propertiesreport.htm"
toc_path: "Modelling, data and results|3D buoys"
source_hash: "aac00e4e23470879fc0fc86805341f2975b761fc.html"
topics: [3D buoys, properties, weight, buoyancy, mass, statics accuracy]
entities_referenced: [3D Buoy]
concepts_referenced: [3D buoy properties, weight, buoyancy, submerged weight, mass, displaced mass, submerged mass, statics force accuracy, static equilibrium, characteristic force, tolerance]
related_pages: ["3Dbuoys,Results.md", "3Dbuoys,Data.md"]
last_ingested: "2026-05-05"
---
# 3D buoys: Properties report

## Summary
This page documents the 3D buoy properties report available from the data form popup menu. It reports weight, buoyancy, submerged weight, mass, displaced mass, submerged mass, and statics force accuracy (when the buoy is included in statics). The statics force accuracy section explains how the convergence criterion works and how the characteristic force is calculated.

## Key Content

### Properties
The 3D buoy properties report reports the following:

- **Weight**: The force due to gravity acting on the buoy's mass.
- **Buoyancy**: The weight of water displaced by the buoy's volume, based on a nominal water density.
- **Submerged weight**: Weight $-$ buoyancy.
- **Mass**: The buoy's mass.
- **Displaced mass**: The mass of water displaced by the buoy's volume, based on a nominal water density.
- **Submerged mass**: Mass $-$ displaced mass.

### Statics Force Accuracy
This is only reported if the buoy is included in statics.

The static analysis searches for an equilibrium position where the resultant out-of-balance load on the buoy is zero. Because computers have limited numerical precision, the static analysis cannot always find a configuration where the out-of-balance load is exactly zero. OrcaFlex accepts a position as a static equilibrium position if the largest out-of-balance load component is less than the statics accuracy.

The statics force accuracy is $\textit{tol} \times |\vec{f}_\textrm{char}|$, where $\textit{tol}$ is the whole system statics tolerance and the characteristic force $\vec{f}_\textrm{char}$ is calculated internally based on the forces applied by coupled objects.

Reducing the tolerance value will give a more accurate static equilibrium position, but will take more iterations. OrcaFlex may not be able to achieve the tolerance specified if it is too small, since the computer has finite numerical precision.

## Cross-References
- [[3Dbuoys,Results.md|3D buoys: Results]] -- available results
- [[3Dbuoys,Data.md|3D buoy data]]
- Environment,Seadensitydata.htm -- nominal water density
- Buoyandvesselstatics.htm -- buoy and vessel statics
- Generaldata,Statics.htm -- whole system statics tolerance and convergence
- Allobjectsdataform.htm -- characteristic scales
- Dataforms.htm -- data form properties popup menu
