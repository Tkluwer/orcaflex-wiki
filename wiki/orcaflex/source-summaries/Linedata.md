---
title: "Line data"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linedata.htm"
toc_path: "Modelling, data and results|Lines|Line data"
source_hash: "40bf845b8b6be158dc9546cf3daf2b826c1d214b.html"
topics: ["line data", "torsion", "end connections", "line representation", "p-y model", "wave calculation", "characteristic scales", "top end", "bottom end"]
entities_referenced: ["Line", "Line Type", "P-y Model", "Constraint"]
concepts_referenced: ["torsional-effects", "finite-element-representation", "analytic-catenary-representation", "line-end-orientation", "lay-azimuth", "touchdown", "contents-pressure", "truss-structures", "mid-line-connections", "wave-calculation-method", "characteristic-scales"]
related_pages: ["Lines.md", "Lineresults.md", "Linedata,Statics.md", "Linedata,Structure.md", "Linedata,Endconnections.md", "Linedata,Contents.md", "Linedata,Mid-lineconnections.md", "Linetypes,Structuredata.md", "P-ymodels,Data.md", "Linesetupwizard.md", "Allobjectsdataform.md"]
last_ingested: "2026-05-05"
---
# Line Data

## Summary
The Line data page documents the principal input parameters for configuring a line object in OrcaFlex. It covers the line's name, whether torsional effects are included, the designation of top and bottom ends (which determines the sense of the line), the modelling representation (finite element or analytic catenary), how length and end orientations are specified, optional P-y soil models for buried sections, the wave calculation method, and characteristic scales for iterative solver convergence. Several parameters serve as gateways to sub-forms that define the line's structure, end connections, contents, statics method, and mid-line connections.

## Key Content

### Name
Used to refer to the line. (Links to the general model naming convention.)

### Include Torsion
Torsional effects can be included or ignored for each line in the model. If torsion is included then the line type torsional properties must be specified.

To see the line orientation on the 3D view, you can tell OrcaFlex to draw the node axes at each node. These axes show you how the line is behaving torsionally.

> **Notes:**
> - The node axes are drawn using the node pen, defined on the line data form.
> - If torsion is included for a line, you must define the torsional orientation at each end of the line. This is done by setting the gamma angle of the end connections on the line data form. The gamma angle determines the torsional position of the line end. To check visually that you have the orientation you expect, you can draw the node axes.
> - If torsion is included for a line, the static analysis should also include the effects of torsion -- otherwise the simulation will start from a position that is not in torsional equilibrium and an unstable simulation may result. We recommend that the **full statics** option is selected, as this is the only line statics option in OrcaFlex that includes the effects of torsion.

### Top End
This is used to define the **sense** of the line. Some calculations performed by OrcaFlex need to know which end of the line (**end A** or **end B**) is at the top, and which end is at the bottom. You specify which is at the top, and OrcaFlex assumes that the other end is at the bottom.

Suppose you have a line with the top end connected to a vessel, and the bottom end anchored to the seabed. If you wish to measure arc length from the vessel then you should connect end A to the vessel, make end B anchored and set the top end to end A. On the other hand, if you wish to measure arc length from the seabed then you should connect end B to the vessel, make end A anchored and set the top end to end B.

The top and bottom end settings are used by OrcaFlex as follows:

1. The lay azimuth defines a lay direction starting from the bottom end and moving towards the top end.
2. The touchdown results point is determined by starting at the top end and moving towards the bottom end until the first node in contact with the seabed is reached.
3. The contents pressure reference Z level can be set to '~', which means the $Z$ level of the top end in the reset state.
4. The line setup wizard uses the bottom end when calculating anchor positions and also for the layback calculation.

If the line is not in contact with the seabed then top and bottom end designations are somewhat arbitrary. You are free to make whatever choice suits your model, but remember that the contents pressure will be referenced from the top end. If the entire line is in contact with the seabed, then again you are free to make whatever choice of top and bottom ends suits your model.

### Representation
Specifies how the line should be modelled. You may choose between:

- **Finite element** representation
- **Analytic catenary** representation

### Length and End Orientations
There are two options:

1. **Explicit:** section lengths and end orientations must be specified explicitly by the user.
2. **Calculated from end positions:** OrcaFlex will set the section lengths and end orientations automatically from the end positions, such that the total unstretched length of the line is equal to the distance between end A and end B in reset state, and the $z$-axis of the local axes at each end will point along the straight line running from end A to end B (with the $y$-axis chosen to be horizontal). This option, together with the section weighting and end offset data, can be used to simplify model building for **truss structures**.

> **Notes:**
> - Free constraints can be used in such truss structure models to embody the degrees of freedom at the points where several structural members meet.
> - The **calculated from end positions** option cannot be used in conjunction with mid-line connections.

### P-y Model
Defines (optionally -- the default is **none**) the P-y model used to define horizontal soil loads for a vertical line that extends beneath the seabed.

### Wave Calculation Method
Specifies which wave calculation method will be used when computing the line's wave kinematics during the simulation. The default value is **specified by environment**, which means that the global method specified on the environment form will be used; this may be over-ridden for individual lines.

### Characteristic Scales
For some models it may be desirable to explicitly set a characteristic length and characteristic force for the line. These characteristic scales directly affect the convergence criteria of the iterative solvers employed in the analysis. The data does not appear on the line data form but can be found on the all objects data form.

## Cross-References
- [[Lines.md|Lines]] -- overview of the Line entity and lumped mass model
- [[Lineresults.md|Line results]] -- available results for line analyses
- Linedata,Statics.htm -- line statics options (not yet ingested)
- Linedata,Structure.htm -- line structure data (section lengths, segmentation) (not yet ingested)
- Linedata,Endconnections.htm -- end connection data (not yet ingested)
- Linedata,Contents.htm -- line contents data (not yet ingested)
- Linedata,Mid-lineconnections.htm -- mid-line connections (not yet ingested)
- Linetypes,Structuredata.htm -- line type torsional stiffness and structural properties (not yet ingested)
- P-ymodels,Data.htm -- P-y model data form (not yet ingested)
- Linesetupwizard.htm -- line setup wizard (not yet ingested)
- Allobjectsdataform.htm -- all objects data form (characteristic scales) (not yet ingested)
- Linetheory,Lineendorientation.htm -- torsional position of the line end (not yet ingested)
- Staticanalysis.htm -- static analysis (not yet ingested)
- Preferences.htm -- preferences for 3D view node axes (not yet ingested)
- Constraints.htm -- free constraints for truss structures (not yet ingested)
