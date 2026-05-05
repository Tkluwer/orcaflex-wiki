---
title: "Turbine data: Blades"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Turbinedata,Blades.htm"
toc_path: "Modelling, data and results|Turbines|Turbine data"
source_hash: "b7e85f038c53ec0d5f4cd74b5f362d7f67376942.html"
topics: [turbines, blades, blade-count, pre-cone, pitch-control, blade-pitch, pitch-controller, blade-dofs, segmentation, wing-type, rayleigh-damping, rotating-frame]
entities_referenced: [Turbine]
concepts_referenced: [blade count, pre-cone angle, pitch control, initial pitch, pitch controller, blade degrees of freedom, rotating frame, inertial frame, Rayleigh damping, blade sections, blade segments, wing type, segmentation]
related_pages: ["Turbinedata.md", "Turbinedata,Bladeprofile.md", "Turbinedata,BEMandUA.md", "Turbinetheory,Blades.md", "Turbinetheory,Aerodynamicload.md", "Wingtypedata.md", "Externalfunctions.md", "Rayleighdamping.md", "Turbinedata,Hub.md", "Dynamicanalysis.md"]
last_ingested: "2026-05-05"
---
# Turbine data: Blades

## Summary
This page covers all data defining the blades of a wind turbine: blade count, pre-cone angle, pitch control mode (common or individual), initial pitch, pitch controller (external function), blade degrees of freedom (fixed or free with choice of solving frame), Rayleigh damping for free blades, and blade section specifications (section count, length, segmentation, and wing type assignment). Sign convention notes are provided for clockwise and anticlockwise rotation sense.

## Key Content

### Blade count

The number of blades.

### Pre-cone angle

The angle the blade $z$-axis makes with the turbine frame $xy$-plane; a positive pre-cone rotates the blade $z$-axes away from the turbine frame $z$-axis.

### Pitch control mode

- **Common**: all blades share the same pitch value.
- **Individual**: each blade has an independent pitch value.

### Initial pitch

The initial angle between the blade's fitting frame (fixed relative to the hub) and its root frame. This pitch angle can subsequently be altered by a pitch controller during the dynamics simulation.

For clockwise rotation sense: positive pitch rotates the root frame anticlockwise about the blade $z$-axis relative to its fitting frame. For anticlockwise rotation sense: positive pitch rotates clockwise. For common pitch control mode, the initial pitch is specified for the first blade; for individual, it is specified for each blade.

### Pitch controller

Specifies the external function (if any) that controls the blade pitch in dynamics by returning the pitch angle (in radians) and its first two derivatives. If **none**, the pitch remains at the initial pitch throughout the simulation.

A guide to using external functions to model turbine controllers is available at https://github.com/Orcina-Ltd/turbine-controllers (includes example Python controllers and an example of using external functions to wrap a Bladed style control DLL).

**Notes**:
- For clockwise rotation sense, the sign convention for blade pitch (positive = anticlockwise) is contrary to the usual OrcaFlex convention. For anticlockwise rotation sense, the sign convention is consistent.
- If the **imposed motion consistent with solver** option is checked (implicit integration scheme only), the pitch controller need only return the pitch angle. The returned derivatives will be ignored and determined by the solver instead.

### Blade DOFs

Determines whether blade nodes have calculated degrees of freedom. If **fixed**, each blade is represented by a rigid body. If **free**, the calculation includes six DOFs (three translational and three rotational) for each node, allowing the blades to deform. To model deformation, the blade profile stiffness and inertia data must be specified.

### DOFs solved in

Determines which frame of reference the blade degrees of freedom are solved in:
- **Rotating frame**: Non-inertial reference frame that rotates with the hub. For a spinning turbine, this offers a more natural choice, generally resulting in more stable simulation and supporting a larger time step.
- **Inertial frame**: Fixed global reference frame. Per solver iteration this can be a little more efficient, but the reduction in iteration count and potential for larger time steps often makes the rotating frame a more efficient choice overall.

The methods are mathematically equivalent for a sufficiently small time step, and the physics is independent of this choice. Not available when blade DOFs are **fixed**.

**Note**: If the turbine's initial rotor angular velocity is non-zero, the blade degrees of freedom are always solved in the rotating frame in statics, irrespective of the frame chosen to solve DOFs in. In this case, it is recommended that the rotating frame be selected to ensure consistency between statics and dynamics.

### Rayleigh damping coefficients

A named Rayleigh damping coefficient data set. May be set to '(no damping)'. Not available when blade DOFs are **fixed** or when using the explicit integration scheme. Mass proportional Rayleigh damping acts to damp out rigid body motions; this is inappropriate for a turbine blade and the mass proportional coefficient must be set to zero.

### Blade section count

The number of sections used to represent the blade. Defined sequentially from root to tip.

### Section length

The unstretched length of each section.

### Target segment length, number of segments

These determine segmentation. If target segment length is '~', the number of segments in the section is set according to the **number of segments**. Otherwise, segmentation is based on the **target segment length**, and the number of segments reports the actual number used: (section length / target segment length) rounded to the nearest integer.

The properties of each segment are determined from linear interpolation of the blade profile, evaluated at the mid-segment arc length.

### Wing type

The wing type used to represent the aerofoil for each blade section. The lift, drag and moment coefficients used in calculating the aerodynamic load on the segment are obtained by interpolating the wing type data.

### Cumulative length, cumulative segments

Report-only columns showing cumulative length and cumulative number of segments counting from the first section.

## Cross-References

- [[Turbinedata.md|Turbine data]] -- parent data form
- [[Turbinedata,Bladeprofile.md|Blade profile]] -- stiffness and inertia data for free blades
- [[Turbinedata,BEMandUA.md|BEM and UA]] -- aerodynamic control parameters
- [[Turbinetheory,Blades.md|Theory: blades]] -- structural frame and node details
- [[Turbinetheory,Aerodynamicload.md|Theory: aerodynamic load]] -- wing load calculation
- [[Wingtypedata.md|Wing type data]] -- aerofoil coefficients
- [[Externalfunctions.md|External functions]] -- pitch controller implementation
- [[Rayleighdamping.md|Rayleigh damping]] -- damping coefficient data
- [[Turbinedata,Hub.md|Turbine hub]] -- initial rotor state
- [[Dynamicanalysis.md|Dynamic analysis]] -- simulation stages and ramping
