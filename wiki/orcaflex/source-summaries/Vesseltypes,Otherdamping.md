---
title: "Vessel types: Other damping"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseltypes,Otherdamping.htm"
toc_path: "Modelling, data and results|Vessels|Vessel types"
source_hash: "9ade718e3540309f6d78ab475d3ac5b75f31fcb7.html"
topics: [vessel types, other damping, drag, damping coefficients, frame of reference, cross-flow drag, quadratic damping, linear damping, symmetry]
entities_referenced: [Vessel, VesselType]
concepts_referenced: [other damping, linear damping, quadratic damping, cross-flow drag model, frame of reference, reference origin, wave frequency motion, low frequency motion, primary motion, vessel axes, symmetry convention, diffraction frame]
related_pages: [Vessels.md, Vesseltypes.md, Vesseltypes,Currentandwindloads.md, Vesseltypes,Stiffness,addedmassanddamping.md, Vesseldata,Calculationdata.md, Vesseltheory,Framesofreference.md, Vesseltheory,Otherdamping.md, Vesseltypes,Conventions.md, Vesseldata.md]
last_ingested: "2026-05-05"
---
# Vessel types: Other damping

## Summary
This page describes the **other damping** facility on the vessel type data form, which allows incorporation of damping sources not covered by explicit modelling (current/wind loads, wave radiation damping, wave drift damping). Examples include viscous roll damping. The page covers the reference origin, which part of primary motion velocity to use (wave frequency, low frequency, or total), frame of reference options, and the linear and quadratic damping coefficients. The symmetry convention affects how quadratic coefficients are applied (cross-flow drag model for circular symmetry).

## Key Content

There are various sources of drag or damping on vessel motion. OrcaFlex models most of these explicitly: current and wind loads, wave radiation damping, wave drift damping. In addition, OrcaFlex offers **other damping** as a way to incorporate other sources of damping which do not fall into any of these categories. Viscous roll damping, for example, is a wave frequency effect which is not covered by any of these specific damping forms.

Other damping is specified using data on the vessel type data form, all of which are automatically Froude scaled to the vessel length if it differs from that of the vessel type. The other damping load will only be applied if other damping is included.

### Reference origin
The point on the vessel to which the **damping coefficients** refer. The relative velocity used to calculate the other damping load is the value at this reference origin, and the other damping load is applied at this point. It is given relative to vessel axes.

**Note:** The other damping coefficients are the diagonal terms of the damping matrix, so no coupling effects (surge-pitch, sway-roll, etc.) are applied at the **reference origin**, and coupling effects will only be included due to the offset of the reference origin from the vessel origin. The **reference origin** should therefore be close to the overall centre of damping load, where such coupling effects are small.

### Calculated from primary
Specifies the part of primary motion velocity used to calculate the other damping load: **wave frequency motion**, **low frequency motion** or **total motion**.

### Frame of reference
The axis directions used when calculating the damping load.

- **primary low frequency heading:** The surge damping coefficient is applied to the component of input velocity along a vessel $x$-axis which only swings in the horizontal plane following vessel low frequency yaw. The resulting force then acts along that slowly-yawing direction.
- **diffraction:** The $x$ input velocity component is taken along a vessel $x$-axis that rotates with *the whole* of the vessel angular motion (roll, pitch and yaw). This component is scaled by the surge coefficient, and the resulting force applied using the same, unfiltered $x$ direction.
- **matching calculation mode:** Bases the frame of reference on the calculation mode chosen for each vessel. In filtering mode, the primary low frequency heading frame is used; in QTF modification mode, the diffraction frame is used.

Other damping is unusual, because there is no specific physical model represented by these data. In the absence of any other guidance, it is simplest to try to use a single consistent set of axes.

### Damping coefficients
Damping coefficients may be given for all six vessel degrees of freedom, and are given relative to the frame of reference described above. Two sets of coefficients are available: **linear** and **quadratic**.

**Note:** The vessel type symmetry convention affects the way quadratic coefficients are used. If the symmetry is **circular**, then a cross-flow drag model, with a vertical axis, is applied for the quadratic term. For other symmetries, the quadratic coefficients are used with a drag model that treats each direction of motion independently.

## Cross-References
- [[Vessels.md]] -- vessel objects
- [[Vesseltypes.md]] -- vessel type data form
- [[Vesseltypes,Currentandwindloads.md]] -- current and wind load damping
- [[Vesseltypes,Stiffness,addedmassanddamping.md]] -- wave radiation damping
- [[Vesseldata,Calculationdata.md]] -- included effects and primary motion
- [[Vesseltheory,Framesofreference.md]] -- vessel axes and frame of reference
- [[Vesseltheory,Otherdamping.md]] -- other damping theory details
- [[Vesseltypes,Conventions.md]] -- symmetry conventions
- [[Vesseldata.md]] -- vessel length and Froude scaling
