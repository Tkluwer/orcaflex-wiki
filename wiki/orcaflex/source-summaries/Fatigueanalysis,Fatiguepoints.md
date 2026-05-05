---
title: "Fatigue analysis: Fatigue points"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Fatigueanalysis,Fatiguepoints.htm"
toc_path: "Fatigue analysis"
source_hash: "b6f2e8c16e45b46d05c2f726bc592e66a7eaa782.html"
topics: ["fatigue analysis", "fatigue points", "arc length", "circumferential position", "radial position", "theta", "stress diameters", "homogeneous pipe", "stress factors", "mooring fatigue"]
entities_referenced: ["Line"]
concepts_referenced: ["fatigue points", "arc length", "radial position", "circumferential position", "stress diameters", "number of thetas", "homogeneous pipe stress", "stress factors", "mooring fatigue", "cross section"]
related_pages: ["Fatigueanalysis,Analysisdata.md", "Fatigueanalysis,Data.md", "Fatigueanalysis,Componentsdata.md", "Linetheory,Pipestresscalculation.md", "Linetypes,Stressdata.md"]
last_ingested: "2026-05-05"
---
# Fatigue analysis: Fatigue points

## Summary
This page defines the concept of fatigue points -- the discrete locations along a line where damage is calculated. Each fatigue point is specified by its arc length $z$ and, depending on the damage calculation method, its radial and circumferential position $(r,\theta)$ within the cross section. The specification of $(r,\theta)$ varies by damage method: homogeneous pipe stresses use stress diameters, stress factors embed $r$ implicitly, and mooring fatigue ignores cross-sectional variation entirely.

## Key Content

Damage is calculated at a number of **fatigue points** along the line. These are defined by their arc length $z$ and, depending on the damage calculation, their radial and circumferential position $(r,\theta)$ in the cross section at that arc length, where $r$ is the radial distance from the centre-line and $\theta$ is measured from the line's local x-axis towards its y-axis.

Arc length is determined by the analysis data arc length intervals. Cross-sectional position is specified as follows.

### Damage calculated by homogeneous pipe stresses
OrcaFlex calculates the damage at either the inner, outer, mid-wall, or a user-specified point of the pipe. These correspond to a radius $r$ based on stress diameters as follows:

1. **Inner**: $r = \frac12 I\!D_\textrm{stress}$
2. **Outer**: $r = \frac12 O\!D_\textrm{stress}$
3. **Mid**: $r = \frac12 (I\!D_\textrm{stress} + O\!D_\textrm{stress})$
4. **Specified**: $r = \textrm{user-specified value}$

For $\theta$, we calculate damage at equally spaced intervals determined by the specified number of thetas. For example, if you specify $16$ theta values, then they will be equally spaced at $360\degree/16 = 22.5\degree$ intervals $0\degree$, $22.5\degree$, $45\degree$ etc.

See the pipe stress calculation topic for a diagram and definitions of these terms.

### Damage calculated by stress factors
For stress factor fatigue, the radial position $r$ is implicit in the stress factors, so is not explicitly required by the calculation. Damage is calculated at circumferential locations $\theta$ determined by the specified number of thetas, as described above for homogeneous pipes.

### Mooring fatigue damage
In mooring fatigue, radial and circumferential variation are not considered at all: there is simply a single fatigue point at each arc length considered.

## Cross-References
- [[Fatigueanalysis,Analysisdata.md|Analysis data]] -- arc length intervals, number of thetas, radial position
- [[Fatigueanalysis,Data.md|Fatigue analysis: Data]] -- damage calculation methods
- [[Fatigueanalysis,Componentsdata.md|Components data]] -- stress factors
- [[Linetheory,Pipestresscalculation.md|Pipe stress calculation]] -- diagram and definitions of stress diameters
- [[Linetypes,Stressdata.md|Line types: Stress data]] -- stress diameters
