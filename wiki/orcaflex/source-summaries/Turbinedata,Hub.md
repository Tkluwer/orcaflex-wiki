---
title: "Turbine data: Hub"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Turbinedata,Hub.htm"
toc_path: "Modelling, data and results|Turbines|Turbine data"
source_hash: "18adc72a0e14a1f47bbe0e79f9b29850c6667baf.html"
topics: [turbines, hub, radius, mass, moments-of-inertia, centre-of-mass, main-shaft, stiffness, damping, initial-rotor-angle, initial-rotor-velocity, quasi-dynamic]
entities_referenced: [Turbine, Hub]
concepts_referenced: [hub radius, hub mass, hub inertia, centre of mass, main shaft stiffness, main shaft damping, initial rotor angle, initial rotor angular velocity, quasi-dynamic equilibrium]
related_pages: ["Turbinedata.md", "Turbinedata,Blades.md", "Turbinedata,Generator.md", "Staticanalysis.md", "Turbinetheory,Blades.md", "Turbinetheory,Aerodynamicload.md"]
last_ingested: "2026-05-05"
---
# Turbine data: Hub

## Summary
This page covers the hub data for wind turbines: hub radius (defining blade root offset along the pre-coned direction), mass and moments of inertia, centre of mass offset along the main shaft, main shaft rotational stiffness and damping, and the initial rotor state (angle and angular velocity). A key concept is the quasi-dynamic equilibrium used in statics when the initial rotor angular velocity is non-zero: the blade DOFs and aerodynamic loads are evaluated in the rotating hub frame, fully capturing steady-state loads for a smooth statics-to-dynamics transition.

## Key Content

### Radius

The radius of the hub. It specifies the offset of the blade root, from the turbine's origin, along the pre-coned blade direction.

### Mass and moments of inertia

The mass and the mass moments of inertia of the hub about the centre of mass. The axial moment of inertia is about the main shaft. The transverse moment of inertia is about any axis through the centre of mass and perpendicular to the main shaft.

### Centre of mass

The offset of the centre of mass, relative to the turbine frame, along the main rotor shaft. This value is positive in the turbine $z$-axis direction.

### Main shaft stiffness and damping

The linear rotational stiffness and damping of the main shaft. If the stiffness is infinity, a rigid connection is made between the hub and the gearbox's main shaft output (damping is unused). If the stiffness is finite, a degree of freedom is introduced and the hub can rotate, about the main shaft axis, relative to the gearbox's main shaft output.

### Initial rotor state

The turbine's initial rotor angle and angular velocity, in the direction of the rotation sense, used in statics.

The **initial rotor angle** is defined as the angle between the blade 1 root $z$-axis, projected onto the turbine $xy$-plane, and the turbine $x$-axis.

The **initial rotor angular velocity** is the speed of the main shaft. If non-zero, then in statics the turbine is no longer in a true static equilibrium. Instead, the blade degrees of freedom and the aerodynamic load are evaluated in the non-inertial hub frame, rotating with the initial rotor angular velocity. In this way, the equilibrium can be thought of as being **quasi-dynamic**, fully capturing the steady-state aerodynamic and inertial loading associated with the rotation. This allows for the full system to find an equilibrium in statics that accounts for the rotating turbine loads, which leads to a smooth transition between statics and dynamics.

**Note**: For anticlockwise rotation sense, the sign convention for initial rotor state (positive = anticlockwise about the turbine's $z$-axis) is contrary to the usual OrcaFlex convention.

## Cross-References

- [[Turbinedata.md|Turbine data]] -- parent data form
- [[Turbinedata,Blades.md|Blade data]] -- pre-cone angle, blade DOFs
- [[Turbinedata,Generator.md|Generator data]] -- generator control
- [[Staticanalysis.md|Static analysis]] -- statics reference
- [[Turbinetheory,Blades.md|Theory: blades]] -- blade degrees of freedom
- [[Turbinetheory,Aerodynamicload.md|Theory: aerodynamic load]] -- aerodynamic loading
