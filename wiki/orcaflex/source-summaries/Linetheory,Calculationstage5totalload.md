---
title: "Line theory: Calculation stage 5 total load"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linetheory,Calculationstage5totalload.htm"
toc_path: "Theory|Line theory"
source_hash: "dce2ffd92109589182be75eb9d537e60032e524f.html"
topics: ["theory", "line", "total-load", "force-summation"]
entities_referenced: ["Line"]
concepts_referenced: ["structural-forces", "total-load", "force-summation"]
related_pages: ["orcflex/source-summaries/Linetheory,Calculationstage1tensionforces.md", "orcflex/source-summaries/Linetheory,Calculationstage2bendmoments.md", "orcflex/source-summaries/Linetheory,Calculationstage3shearforces.md", "orcflex/source-summaries/Linetheory,Calculationstage4torsionmoments.md", "orcflex/source-summaries/Linetheory,Hydrodynamicandaerodynamicloads.md"]
last_ingested: "2026-05-05"
---
# Line theory: Calculation stage 5 total load

## Summary
The final stage combines all previously calculated structural loads (two from each adjacent segment per node) with non-structural loads (weight, drag, added mass, etc.) to give the total force and moment on each node.

## Key Content

### Force summation
Each mid-node receives, from previous stages (two per adjacent segment):
- **Tension forces** (stage 1)
- **Bend moments** (stage 2)
- **Shear forces** (stage 3)
- **Torque moments** (stage 4, if torsion included)

These structural loads are added together and combined with non-structural loads:
- Weight
- Drag (hydrodynamic and aerodynamic)
- Added mass
- Lift
- Slam forces
- Other external loads

Result: total force and total moment on each node.

## Cross-References
- [[Linetheory,Calculationstage1tensionforces.md|Stage 1: Tension forces]]
- [[Linetheory,Calculationstage2bendmoments.md|Stage 2: Bend moments]]
- [[Linetheory,Calculationstage3shearforces.md|Stage 3: Shear forces]]
- [[Linetheory,Calculationstage4torsionmoments.md|Stage 4: Torsion moments]]
- [[Linetheory,Hydrodynamicandaerodynamicloads.md|Hydrodynamic and aerodynamic loads]] — non-structural loads
- [[Linetheory,Structuralmodeldetails.md|Structural model details]] — five-stage overview
