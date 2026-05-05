---
title: "Line results: Moments"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Lineresults,Moments.htm"
toc_path: "Modelling, data and results|Lines|Line results"
source_hash: "2931a4f820b92f4d2db184a9135967180c2aa713.html"
topics: ["line", "results", "moments", "bend moment", "curvature", "bend radius", "torque", "torsion"]
entities_referenced: ["Line"]
concepts_referenced: ["bend moment", "curvature", "bend radius", "normalised curvature", "torque", "strain induced torque", "pre-bend", "nonlinear bend stiffness", "in-plane", "out-of-plane", "tension/torque coupling", "allowable curvature", "minimum bend radius", "segment length sensitivity"]
related_pages: ["Lineresults,Endloads.md", "Linetheory,Linelocalorientation.md", "Lineresults.md", "Linedata,Pre-bend.md", "Linetypes,Structuredata.md", "Linetypes,Limitsdata.md", "Linetheory,Calculationstage4torsionmoments.md", "Linedata.md"]
last_ingested: "2026-05-05"
---
# Line results: Moments

## Summary
This page documents the moment-related results for lines, available at mid-segment points and line ends. Results cover bend moment (magnitude, components in local x/y, user-specified theta direction, and in-plane/out-of-plane), curvature (same component breakdown, with pre-bend offset and nonlinear bend stiffness caveats), normalised curvature (curvature divided by allowable curvature with tension-dependent MBR), bend radius (1/curvature, with zero yielding infinity), torque (axial component, torsion only), and strain induced torque (tension/torque coupling contribution, $k_\mathrm{tt}\ \epsilon$, torsion only). Segment length sensitivity warnings are given for curvature and bend radius accuracy.

## Key Content

### Bend moment, x bend moment, y bend moment, bend moment component, in plane bend moment, out of plane bend moment
Available at mid-segment points and line ends. The magnitude of bend moment, its components in the local x and y-directions, its component in the user-specified local direction theta and its components in the in-plane and out-of-plane directions.

The out-of-plane direction is normal to both the line's axis (at the specified arc length) and the vertical direction. The in-plane direction is normal to both the line's axis and the out-of-plane direction.

If the line's axis is vertical then these directions are ill-defined and therefore no values can be reported.

### Curvature, x curvature, y curvature, curvature component, in plane curvature, out of plane curvature
Available at mid-segment points and line ends. The magnitude of curvature, its components in the local x and y-directions, its component in the user-specified local direction theta and its components in the in-plane and out-of-plane directions.

When pre-bend is modelled, curvature results are reported relative to the pre-bent curvature.

> **Note:** When using nonlinear bend stiffness, the reported mid-segment curvature depends on whether the bend stiffness is specified to be hysteretic or not.

> **Warning:** Curvature results are accurate only if the segment length is sufficiently short. The accuracy may be judged by performing a sensitivity study on segment length in the area of interest.

### Normalised curvature
Available at mid-segment points and line ends. Defined as curvature divided by allowable curvature.

If minimum bend radius (MBR) varies with tension, then that variation is taken into account when calculating normalised curvature.

### Bend radius, x bend radius, y bend radius, bend radius component, in plane bend radius, out of plane bend radius
Available at mid-segment points and line ends. The magnitude of bend radius, its components in the local x and y-directions, its component in the user-specified local direction theta and its components in the in-plane and out-of-plane directions, as defined above.

When pre-bend is modelled these results are reported relative to the pre-bent curvature.

> **Notes:**
> - Bend radius is defined as 1 / curvature. If the curvature is zero, a value of infinity is reported.
> - When using nonlinear bend stiffness, the reported mid-segment curvature (and hence bend radius) depends on whether the bend stiffness is specified to be hysteretic or not.

> **Warning:** Bend radius results are accurate only if the segment length is sufficiently short. The accuracy may be judged by performing a sensitivity study on segment length in the area of interest.

### Torque
Available at mid-segment points and line ends only, and only for lines with torsion included. The component of structural moment along the line axis.

### Strain induced torque
Available at mid-segment points only, and only for lines with torsion included. This is the tension / torque coupling contribution to torque, $k_\mathrm{tt}\ \epsilon$.

## Cross-References
- [[Lineresults,Endloads.md|Line results: End loads]] -- line ends where results are available
- [[Linetheory,Linelocalorientation.md|Line theory: Line local orientation]] -- local x and y directions
- [[Lineresults.md|Line results]] -- cross-section theta direction specification
- [[Linedata,Pre-bend.md|Line data: Pre-bend]] -- pre-bend modelling
- [[Linetypes,Structuredata.md|Line types: Structure data]] -- nonlinear bend stiffness and hysteresis
- [[Linetypes,Limitsdata.md|Line types: Limits data]] -- minimum bend radius and allowable curvature
- [[Linetheory,Calculationstage4torsionmoments.md|Line theory: Calculation stage 4 -- torsion moments]] -- tension/torque coupling
- [[Linedata.md|Line data]] -- torsion inclusion
