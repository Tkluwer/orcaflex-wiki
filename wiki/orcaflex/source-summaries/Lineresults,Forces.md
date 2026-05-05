---
title: "Line results: Forces"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Lineresults,Forces.htm"
toc_path: "Modelling, data and results|Lines|Line results"
source_hash: "1fabd2dbbad68185ef467b4035990d3eddb94fda.html"
topics: ["line", "results", "forces", "tension", "shear", "sidewall-pressure", "VIV", "drag-amplification", "linerresults"]
entities_referenced: ["Line", "LineType"]
concepts_referenced: ["effective-tension", "wall-tension", "normalised-tension", "twist-induced-tension", "tension-torque-coupling", "sidewall-pressure", "shear-force", "x-shear", "y-shear", "in-plane-shear", "out-of-plane-shear", "VIV-vortex-force", "inline-drag-amplification-factor", "tensile-stress-loading-factor", "additional-bending-stiffness", "time-domain-VIV", "wake-oscillator"]
related_pages: ["Lineresults.md", "Lineresults,Endloads.md", "Linetheory,Linepressureeffects.md", "Linetypes,Stressdata.md", "Linetypes,Structuredata.md", "Linetypes,Limitsdata.md", "Linetheory,Calculationstage1tensionforces.md", "Linetheory,Linelocalorientation.md", "Timedomainmodels.md", "Wakeoscillatormodels.md", "VIVanalysis.md", "Coordinatesystems.md", "Linedata.md", "Linetypes,Geometry,massexpansiondata.md"]
last_ingested: "2026-05-05"
---
# Line results: Forces

## Summary
This page documents the force-related results available for OrcaFlex lines. Results include effective tension and wall tension (structural force along the line axis, positive = tension), normalised tension (effective tension / allowable tension), twist-induced tension (tension/torque coupling contribution, for torsion-included lines only), sidewall pressure (product of effective tension and curvature magnitude), shear force (magnitude, x/y components, user-specified theta direction component, and in-plane/out-of-plane components), VIV vortex force (magnitude and components for time domain VIV models), and inline drag amplification factor (for wake oscillator VIV models).

## Key Content

### Effective Tension and Wall Tension
Available at mid-segment points and [line ends](Lineresults,Endloads.htm). The structural force along the line axis. Positive values denote tension, negative values compression.

The reported wall tension is the total wall tension, $T_\mathrm{w}$, scaled by the [tensile stress loading factor](Linetypes,Stressdata.htm#LineTypeStressLoadingFactors), or automatically scaled if homogeneous pipe [additional bending stiffness](Linetypes,Structuredata.htm#HomogeneousPipeAdditionalBendStiffness) is in use.

The [line pressure effects](Linetheory,Linepressureeffects.htm) topic explains the difference between the effective tension, $T_\mathrm{e}$, and the wall tension, $T_\mathrm{w}$. In particular, if the line type [stress diameters](Linetypes,Stressdata.htm#LineTypesStressDiameters) differ from the [outer and inner diameters](Linetypes,Geometry,massexpansiondata.htm#LineTypeDiameters), see the [note on that page](Linetheory,Linepressureeffects.htm#StressDiametersNote).

### Normalised Tension
Defined as effective tension divided by [allowable tension](Linetypes,Limitsdata.htm#LineTypeMaxTension). Available at mid-segment points and [line ends](Lineresults,Endloads.htm); not available if the [allowable tension is '~'](Linetypes,Limitsdata.htm#LineTypeMaxTension).

### Twist Induced Tension
Available at mid-segment points only, and only for lines with [torsion included](Linedata.htm#IncludeTorsion). This is the [tension / torque coupling](Linetheory,Calculationstage1tensionforces.htm#LinesCalculatingTensionForces) contribution to tension, given by $k_\mathrm{tt} \tau / l_0$.

### Sidewall Pressure
Defined as $T_\mathrm{e}|\vec{c}|$, the product of effective tension and the magnitude of curvature.

**Note:** Although this quantity is named pressure, it is not a true pressure value, having units of force per length.

### Shear Force, x Shear Force, y Shear Force, Shear Force Component, In Plane Shear Force, Out of Plane Shear Force
Available at mid-segment points and [line ends](Lineresults,Endloads.htm). The magnitude of structural force normal to the line axis, its components in the [local x and y-directions](Linetheory,Linelocalorientation.htm), its component in the user-specified local direction [theta](Lineresults.htm#CrossSectionRTheta) and its components in the in-plane and out-of-plane directions.

The out-of-plane direction is normal to both the line's axis (at the specified arc length) and the vertical direction. The in-plane direction is normal to both the line's axis and the out-of-plane direction.

If the line's axis is vertical then these directions are ill-defined and therefore no values can be reported.

### Vortex Force Magnitude, Inline Vortex Force, Transverse Vortex Force, GX Vortex Force, GY Vortex Force, GZ Vortex Force
Available only at nodes that use one of the [time domain VIV models](Timedomainmodels.htm). The magnitude of the lift and drag force per unit length of line, and its components in the [VIV directions](Timedomainmodels.htm#VIVDirections) and [global axes directions](Coordinatesystems.htm). For details, see the documentation of the relevant [time domain VIV model](VIVanalysis.htm#VIVTypesOfModel).

### Inline Drag Amplification Factor
Available only at nodes that use one of the [wake oscillator VIV models](Wakeoscillatormodels.htm). The instantaneous value of the [inline drag amplification factor](Timedomainmodels.htm#InlineDragAmplificationFactor).

## Cross-References
- [[Lineresults.md|Line results]] -- parent page; specifying result position and theta direction
- [[Lineresults,Endloads.md|Line results: End loads]] -- end load results
- [[Linetheory,Linepressureeffects.md|Line theory: Line pressure effects]] -- effective vs wall tension, stress diameters note
- [[Linetypes,Stressdata.md|Line type: Stress data]] -- tensile stress loading factor, stress diameters
- [[Linetypes,Structuredata.md|Line type: Structure data]] -- homogeneous pipe additional bending stiffness
- [[Linetypes,Limitsdata.md|Line type: Limits data]] -- allowable tension
- [[Linetheory,Calculationstage1tensionforces.md|Line theory: Calculation stage 1 tension forces]] -- tension/torque coupling
- [[Linetheory,Linelocalorientation.md|Line theory: Line local orientation]] -- local x and y-directions
- [[Timedomainmodels.md|Time domain models]] -- VIV models, VIV directions, drag amplification factor
- [[Wakeoscillatormodels.md|Wake oscillator models]] -- wake oscillator VIV
- [[VIVanalysis.md|VIV analysis]] -- types of time domain VIV model
- [[Coordinatesystems.md|Coordinate systems]] -- global axes
- [[Linedata.md|Line data]] -- include torsion
- [[Linetypes,Geometry,massexpansiondata.md|Line type: Geometry and mass expansion data]] -- outer and inner diameters
