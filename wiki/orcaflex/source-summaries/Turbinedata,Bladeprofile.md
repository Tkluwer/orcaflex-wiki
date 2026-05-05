---
title: "Turbine data: Blade profile"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Turbinedata,Bladeprofile.htm"
toc_path: "Modelling, data and results|Turbines|Turbine data"
source_hash: "7911c1c70ef3c369b8385b6ea9070b6f06cfa4eb.html"
topics: [turbines, blade-profile, geometry, inertia, structure, chord, twist, stiffness, pre-bend, shear-centre, aerodynamic-centre]
entities_referenced: [Turbine]
concepts_referenced: [blade profile, geometry frame, aerodynamic twist, chord, thickness, aerodynamic centre, mass per unit length, radius of gyration, centre of mass, inertia twist, bend stiffness, axial stiffness, torsional stiffness, pre-bend, neutral axis, shear centre, structural twist, structural frame]
related_pages: ["Turbinedata.md", "Turbinedata,Blades.md", "Turbinetheory,Blades.md", "Turbinetheory,Aerodynamicload.md", "Turbineresults.md", "Wingtypedata.md"]
last_ingested: "2026-05-05"
---
# Turbine data: Blade profile

## Summary
This page covers the blade profile data tables that define the geometric, inertial, and structural properties of a turbine blade at discrete arc lengths. These profiles are independent of the blade segmentation. The page explains the frames of reference (geometry frame, inertia frame, structural frame), sign conventions that differ for clockwise and anticlockwise rotation sense, and all the individual data items across the geometry, inertia, and structure tables. OrcaFlex interpolates linearly on arc length to obtain segment mid-point values.

## Key Content

The geometric and structural properties of a blade are represented by blade profile data. These profiles are defined at a number of discrete arc lengths along the blade length and are completely independent of the way the length is divided into sections and segments. The properties are split into separate tables of geometry, inertia, and structure data.

Data should cover the full length of the blade at a resolution fine enough to capture variation. The OrcaFlex calculation requires values for each segment, obtained at the mid-segment arc length by linear interpolation, on arc length, of the profile data.

The figures below show the relationships between the frames of reference. The $z$-axis direction is the same for all frames and is perpendicular to the plane of the profile: referred to as the **blade $z$-axis direction** at that arc length.

Most conventional turbines have a clockwise rotation sense and one figure applies. If the turbine has an anticlockwise rotation sense, the blade profile data is interpreted differently.

### Geometry frame

Blade profile data centres (e.g. shear centre, aerodynamic centre, neutral axis) are specified relative to the **geometry frame**. The geometry frame is located at the leading edge. Its $x$-axis points towards the suction side of the blade. Its $y$-axis points from the leading edge to the trailing edge. For anticlockwise rotation sense, it forms a left-handed coordinate system, contrary to the usual OrcaFlex convention. The geometry frame is also used in the aerodynamic calculation to determine the angle of attack.

### Geometry data (required in all cases)

**Aerodynamic twist**: The cumulative twist of the geometry frame relative to the blade root (excluding any blade pitch). For clockwise rotation sense, positive twist rotates the geometry frame anticlockwise, looking from root to tip. For anticlockwise rotation sense, positive twist rotates clockwise. The sign convention for clockwise rotation sense is contrary to the usual OrcaFlex convention.

**Chord**: The chord length of the profile, used as a reference scale for other geometric data.

**Thickness**: The maximum thickness of the profile, as a percentage of the chord.

**Aerodynamic centre**: The offset of the aerodynamic centre from the leading edge. This is where the relative velocity is calculated and where wing lift force, drag force, and pitching moment are applied. $x$ and $y$ components are given with respect to the geometry frame, as a percentage of the chord.

### Inertia data

**Mass per unit length**: The linear mass density of the blade.

**Rz**: The radius of gyration about the blade $z$-axis through the centre of mass, as a percentage of the chord.

**Ry/Rx**: The ratio of the profile's radii of gyration about the inertia frame $y$ and $x$ axis directions. For constant material density:

\begin{equation}
    \sqrt \frac{I\urm{A,y}}{I\urm{A,x}} = \sqrt \frac{ \int \! \int x^2 \,\ud\! x \ud\! y }{ \int \! \int y^2 \,\ud\! x \ud\! y }
\end{equation}

If density varies:

\begin{equation}
    \sqrt \frac{ \int \! \int \rho(x,y) x^2 \,\ud\! x \ud\! y }{ \int \! \int \rho(x,y) y^2 \,\ud\! x \ud\! y }
\end{equation}

If ~ is given, it is approximated as the ratio of thickness to chord length.

**COM offset**: The offset of the centre of mass relative to the leading edge. This is where weight and inertia act. $x$ and $y$ components with respect to the geometry frame, as a percentage of the chord.

**Inertia twist**: The cumulative twist of the inertia frame relative to the blade root. The inertia frame defines the directions of the principal axes of the inertia tensor. If '~', the inertia twist is assumed to equal the aerodynamic twist. For clockwise rotation sense, positive twist is anticlockwise (contrary to usual OrcaFlex convention).

### Structure data

**EI**: The bend stiffness of the blade, relating bend moment to curvature. Components are defined with respect to the structural frame. Only used if the blade has free degrees of freedom.

**EA**: The axial stiffness of the blade (constant relating tension to strain). Only used if the blade has free degrees of freedom.

**GJ**: The torsional stiffness of the blade (constant relating torque to twist per unit length). Only used if the blade has free degrees of freedom.

**Pre-bend curvature**: For modelling blades which are not straight in their unstressed state. Local curvature components in radians per unit length. For clockwise rotation sense, with respect to a frame equivalent to the structural frame but excluding any structural twist. For anticlockwise rotation sense, the $x$-component is applied using an anticlockwise rotation. Examples: to pre-bend out of the rotor plane and away from the tower (irrespective of blade twist), specify negative curvature about the $y$-axis; to pre-bend so the tip moves in the nominal direction of rotation, specify positive curvature about the $x$-axis. This applies irrespective of rotation sense.

**Note**: When pre-bend is used, curvature results are reported relative to the pre-bent curvature.

**Neutral axis offset**: The offset of the neutral axis from the leading edge. $x$ and $y$ components with respect to the geometry frame, as a percentage of the chord.

**Shear centre offset**: The offset of the shear centre from the leading edge. $x$ and $y$ components with respect to the geometry frame, as a percentage of the chord. This is the axis the structural frames are placed along (passing through segments and nodes of the finite element model). If '~', the shear centre component is assumed equal to the corresponding neutral axis component. If the shear centre is offset from the neutral axis, a coupling is introduced allowing axial strain to induce bending moment, and curvature to induce tension.

**Structural twist**: The cumulative twist of the structural frame relative to the blade root. Stiffness data are defined with respect to the structural frame. If '~', the structural twist is assumed to equal the aerodynamic twist. For clockwise rotation sense, positive twist is anticlockwise (contrary to usual OrcaFlex convention).

## Cross-References

- [[Turbinedata.md|Turbine data]] -- parent data form
- [[Turbinedata,Blades.md|Turbine blades]] -- blade sections and segmentation
- [[Turbinetheory,Blades.md|Theory: blades]] -- segment frames and structural details
- [[Turbinetheory,Aerodynamicload.md|Theory: aerodynamic load]] -- aerodynamic calculation
- [[Turbineresults.md|Turbine results]] -- curvature results with pre-bend
- [[Wingtypedata.md|Wing type data]] -- wing type cross-reference
