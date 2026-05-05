---
title: "Line theory: Structural model details"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linetheory,Structuralmodeldetails.htm"
toc_path: "Theory|Line theory"
source_hash: "8c7106d477b017f1e0af7082dab490784ad910e3.html"
topics: ["theory", "line", "structural-model", "spring-dampers", "tension", "bending", "torsion"]
entities_referenced: ["Line"]
concepts_referenced: ["line-structural-model", "tension", "bending", "torsion", "calculation-stages"]
related_pages: ["orcflex/source-summaries/Linetheory,Overview.md", "orcflex/source-summaries/Linetheory,Calculationstage1tensionforces.md", "orcflex/source-summaries/Linetheory,Calculationstage2bendmoments.md", "orcflex/source-summaries/Linetheory,Calculationstage3shearforces.md", "orcflex/source-summaries/Linetheory,Calculationstage4torsionmoments.md", "orcflex/source-summaries/Linetheory,Calculationstage5totalload.md"]
last_ingested: "2026-05-05"
---
# Line theory: Structural model details

## Summary
Describes the detailed structural model of an OrcaFlex line at mid-node level, showing the three types of spring-dampers (axial, bending, and torsional) and their roles. Introduces the five-stage calculation process for determining forces and moments on each node.

## Key Content

### Spring-damper types
Three types of spring-dampers in the line model:

1. **Axial spring-damper** — at the centre of each segment; applies equal and opposite effective tension force to the nodes at each end of the segment.
2. **Rotational bending spring-dampers** — either side of the node, spanning between the node's axial direction $\vec{n}_\mathrm{z}$ and the segment's axial direction $\vec{s}_\mathrm{z}$.
3. **Torsional spring-damper** — at the centre of each segment (only if torsion is included); applies equal and opposite torque moments to the nodes at each end. If torsion is not included, the two segment halves are free to twist relative to each other.

### Five calculation stages
OrcaFlex uses five sequential stages to calculate forces and moments on each mid-line node:

1. **Tension forces** — see [[Linetheory,Calculationstage1tensionforces.md|Calculation stage 1]]
2. **Bend moments** — see [[Linetheory,Calculationstage2bendmoments.md|Calculation stage 2]]
3. **Shear forces** — see [[Linetheory,Calculationstage3shearforces.md|Calculation stage 3]]
4. **Torsion moments** — see [[Linetheory,Calculationstage4torsionmoments.md|Calculation stage 4]]
5. **Total load** — see [[Linetheory,Calculationstage5totalload.md|Calculation stage 5]]

## Cross-References
- [[Linetheory,Overview.md|Line theory: Overview]] — broader line theory context
- [[Linetheory,Calculationstage1tensionforces.md|Stage 1: Tension forces]]
- [[Linetheory,Calculationstage2bendmoments.md|Stage 2: Bend moments]]
- [[Linetheory,Calculationstage3shearforces.md|Stage 3: Shear forces]]
- [[Linetheory,Calculationstage4torsionmoments.md|Stage 4: Torsion moments]]
- [[Linetheory,Calculationstage5totalload.md|Stage 5: Total load]]
- [[Linedata.md|Line data]] — controls torsion inclusion
