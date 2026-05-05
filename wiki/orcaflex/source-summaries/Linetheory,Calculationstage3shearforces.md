---
title: "Line theory: Calculation stage 3 shear forces"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linetheory,Calculationstage3shearforces.htm"
toc_path: "Theory|Line theory"
source_hash: "dc3300510ca9e19532ae9e795c6c6c67a1a93ad4.html"
topics: ["theory", "line", "shear", "bend-moment", "structural-forces"]
entities_referenced: ["Line"]
concepts_referenced: ["shear-force", "bending-moment", "stiff-rod-model"]
related_pages: ["orcflex/source-summaries/Linetheory,Calculationstage2bendmoments.md", "orcflex/source-summaries/Linetheory,Calculationstage4torsionmoments.md"]
last_ingested: "2026-05-05"
---
# Line theory: Calculation stage 3 shear forces

## Summary
Stage 3 calculates the shear force in each line segment from the rate of change of bend moment along its length. The segment is treated as a straight stiff rod with linearly varying bend moment between its two ends.

## Key Content

### Shear force calculation
Each line segment is a straight stiff rod where the bend moment vector varies linearly from $\vec{m}_1$ (end nearest end A) to $\vec{m}_2$ (other end). The shear force is the constant vector representing the rate of change:

\begin{equation}
\vec{f}_\mathrm{s} = \vec{s}_\mathrm{z} \times \frac1l(\vec{m}_2 - \vec{m}_1)
\end{equation}

Where:
- $l=$ instantaneous segment length
- $\vec{s}_\mathrm{z}=$ segment axial direction
- $\vec{m}_1, \vec{m}_2=$ bend moments from stage 2

This is a vector formula defining both magnitude and direction of the shear force.

### Application
The shear force vector is applied (with opposite signs) to the nodes at each end of the segment.

## Cross-References
- [[Linetheory,Calculationstage2bendmoments.md|Stage 2: Bend moments]] — source of $\vec{m}_1$ and $\vec{m}_2$
- [[Linetheory,Calculationstage4torsionmoments.md|Stage 4: Torsion moments]]
- [[Linetheory,Calculationstage5totalload.md|Stage 5: Total load]]
- [[Linetheory,Structuralmodeldetails.md|Structural model details]] — overall model
