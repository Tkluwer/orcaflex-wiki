---
title: "Line results: End loads"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Lineresults,Endloads.htm"
toc_path: "Modelling, data and results|Lines|Line results"
source_hash: "8d61226524d4920ab548594bbad490fe2ffafb99.html"
topics: ["line", "results", "end-loads", "end-force", "end-moment", "bend-restrictor", "tension", "shear", "linerresults"]
entities_referenced: ["Line", "Vessel", "Turbine", "Link", "Winch"]
concepts_referenced: ["end-load", "end-force", "end-moment", "sign-convention", "end-tension", "end-shear", "end-bend-moment", "end-curvature", "end-torque", "global-axes-components", "local-axes-components", "end-axes-components", "horizontal-end-force", "bend-restrictor-load", "pseudo-curvature", "stiffener", "total-end-load", "end-node-directions", "end-segment-directions", "ball-joint", "no-moment-direction"]
related_pages: ["Lineresults.md", "Lineresults,Forces.md", "Lineresults,Moments.md", "Lineresults,Stressstrain.md", "Lineresults,Angles.md", "Linedata,Endconnections.md", "Linetheory,Linepressureeffects.md", "Linetheory,Structuralmodeldetails.md", "Linetheory,Lineendorientation.md", "Coordinatesystems.md", "Modellingbendrestrictors.md", "Attachments,Stiffeners.md", "Links,Data.md", "Linedata.md", "Linetheory,Lineendorientation.md"]
last_ingested: "2026-05-05"
---
# Line results: End loads

## Summary
This page documents the end load results available for OrcaFlex lines. End loads are based on the end force and end moment vectors at the line end and include structural inertia and added inertia loads. Three groups of results are covered: standard results (effective tension, wall tension, shear force components, bend moment components, curvature, torque, and stress results -- available at line ends as well as mid-segment points), end load magnitude and individual components (in global, local parent object, and end axes directions, including "Total" prefixed results for lines with stiffeners), and the bend restrictor load (a pseudo-curvature measure for pin-connected line ends). The page explains the sign convention (at end A: load applied *by* the line *to* its parent; at end B: load applied *to* the line *by* its parent), treatment of free/released ends and child objects, and the differences between end node values and end segment values.

## Key Content

### Sign Convention
When considering the sign of end load components the question arises as to whether the load reported is that applied by the line to the parent object to which it is connected, or vice versa. The OrcaFlex convention is that the load reported at any point is that applied by the B side of that point to the A side. So at end A we report the end load applied *by* the line *to* its parent (e.g. a vessel), but at end B we report the end load applied *to* the line *by* its parent. This is in keeping with the OrcaFlex convention for the [[Linedata,Endconnections.md#NoMomentDirection|no-moment direction]].

### Treatment of Lines, Vessels, Turbines, Links and Winches Connected to the End Node
Normally, the end force and end moment are the total force and moment acting between the line end and the parent object to which it is connected. These totals include the appropriate contributions from any child objects themselves attached to the end node.

If, however, the line end is [[Linedata,Endconnections.md#LineObject|free]] (or has been [[Linedata,Endconnections.md#LineRelease|released]]), then it is not connected to any parent object, and the end force and end moment are taken to be the total force and moment acting between the line end and any child lines, vessels, turbines, links or winches (but no other objects) connected to the end node. If the end node has no child lines, vessels, turbines, links or winches (or they have been [[Links,Data.md#LinkRelease|released]]), the end load is zero.

## Standard Results

### Effective Tension, Wall Tension, Shear Force, x Shear Force, y Shear Force, Bend Moment, x Bend Moment, y Bend Moment, Curvature, x Curvature, y Curvature
These results are available at both end nodes and mid-segment points, and which are reported depends on the [[Lineresults.md#ResultPoints|result point]]. If you ask for these results at end A or end B, or at an arc length that is closer to a line end than to the nearest mid-segment, then the results reported will be those at the line end; otherwise, the results for the nearest mid-segment point will be reported.

The mid-segment results are documented under [[Lineresults,Forces.md|line results: forces]], [[Lineresults,Moments.md|line results: moments]] and [[Lineresults,Stressstrain.md|line results: pipe stresses]].

At line ends, these results report the components of the end loads in the [[Linetheory,Structuralmodeldetails.md|local node directions]] of the end node, as follows:

1. Effective tension is the component of the end force vector in the end node axial direction $\vec{N}_\mathrm{z}$.
2. Wall tension is derived from the effective tension at the line end, using the [[Linetheory,Linepressureeffects.md|pressure effects formula]].
3. Shear is the component of the end force vector normal to the end node axial direction.
4. x-shear and y-shear are the components of the end force vector in the end node Nx and Ny directions.
5. Torque is the component of the end moment vector in the end node axial direction.
6. Bend moment is the component of the end moment vector normal to the end node axial direction.
7. x-bend moment and y-bend moment are the components in the end node Nx and Ny directions.
8. [[Lineresults,Stressstrain.md|Stress results]] are based on the end load components in the end node axes directions.

### Differences Between End Loads and End Segment Loads
The end values of these results differ from the corresponding values for the end segment for two reasons.

Firstly, they include the loads (weight, buoyancy, drag etc.) on the last half segment adjacent to the end.

Secondly, they are components in the [[Linetheory,Structuralmodeldetails.md|local node directions Nxyz]] at the end node, whereas the end segment values are components with respect to the segment directions (Sx,Sy,Sz). The end node is often not aligned with the end segment because end connection stiffness turns it towards the end orientation direction. For example:

1. If the [[Linedata,Endconnections.md#LineConnectionStiffness|end connection stiffness]] is zero, or if the line end is [[Linedata,Endconnections.md#LineObject|free]] or has been [[Linedata,Endconnections.md#LineRelease|released]], then the end node directions are aligned with the end segment directions. The end node values then differ from the end segment values only by the loads on the end half segment.
2. If the end connection stiffness is infinity (and the end is not free or released) then the end node directions stay aligned with the line [[Linetheory,Lineendorientation.md|end axes]] $\Exyz$. The end node values are then usually in different directions to the end segment values.
3. For intermediate values of end connection stiffness, the end node directions will be somewhere between the two. They will tend to be nearer to the end fitting directions if the end connection stiffnesses are stronger than the line [[Linetypes,Structuredata.md#LineTypeBendStiffness|bend stiffness]] and [[Linetypes,Structuredata.md#LineTypeTorsionalStiffness|torsional stiffness]], but nearer to the end segment directions if it is weaker.

## End Load Magnitude and Components

### End Force, End Moment, Horizontal End Force, End GX/ GY/ GZ Force, End GX/ GY/ GZ Moment, End Lx/ Ly/ Lz Force, End Lx/ Ly/ Lz Moment, End Ex/ Ey/ Ez Force, End Ex/ Ey/ Ez Moment
These results report the magnitude of the end force and end moment vectors, and their components in the following directions:

1. The directions of the [[Coordinatesystems.md|global axes]] $\GXYZ$.
2. The directions of the local axes $\Lxyz$ of the parent object to which the line end is connected. For example, if the line end is connected to a vessel, the $\Lxyz$ axes are the directions of the [[Vesseltheory,Framesofreference.md#V|vessel axes]].
3. The directions of the [[Linetheory,Lineendorientation.md|line end axes]] $\Exyz$.

Horizontal end force is the magnitude of the 2-vector whose components are end GX force and end GY force.

For a line with a [[Modellingbendrestrictors.md#ModellingBendStiffeners|stiffener]] attached, [[Modellingbendrestrictors.md#results|results are reported separately]] for the protected line and its stiffener. However, it is sometimes necessary (e.g. when designing end fittings) to report combined end loads including the load from both the protected line and its stiffener.

End load results are available for the protected line which include the stiffener end load, in addition to the protected line end load. These results are all prefixed with "Total", e.g. **Total end force**, **Total end moment**, **Total end GZ force** etc.

### Bend Restrictor Load
This is defined as bend restrictor load = end force*(1 - cos([[Lineresults,Angles.md#EndForceAngles|end force Ez angle]])). Another commonly used name for this variable is "pseudo-curvature". It is only available for line ends that are pin-connected (zero bending stiffness at the [[Linedata,Endconnections.md#LineConnectionStiffness|line end connection]]) and without a [[Attachments,Stiffeners.md|stiffener]] attached.

## Cross-References
- [[Lineresults.md|Line results]] -- parent page; result points
- [[Lineresults,Forces.md|Line results: Forces]] -- mid-segment force results
- [[Lineresults,Moments.md|Line results: Moments]] -- mid-segment moment results
- [[Lineresults,Stressstrain.md|Line results: Stress / strain]] -- stress results at ends
- [[Lineresults,Angles.md|Line results: Angles]] -- end force Ez angle
- [[Linedata,Endconnections.md|Line data: End connections]] -- connection stiffness, free/released ends, no-moment direction
- [[Linetheory,Linepressureeffects.md|Line theory: Line pressure effects]] -- pressure effects formula for wall tension
- [[Linetheory,Structuralmodeldetails.md|Line theory: Structural model details]] -- local node directions Nxyz
- [[Linetheory,Lineendorientation.md|Line theory: Line end orientation]] -- line end axes Exyz
- [[Coordinatesystems.md|Coordinate systems]] -- global axes
- [[Modellingbendrestrictors.md|Modelling bend restrictors]] -- stiffener results
- [[Attachments,Stiffeners.md|Attachments: Stiffeners]] -- stiffener attachment
- [[Links,Data.md|Links: Data]] -- link release
- [[Linetypes,Structuredata.md|Line type: Structure data]] -- bend stiffness, torsional stiffness
