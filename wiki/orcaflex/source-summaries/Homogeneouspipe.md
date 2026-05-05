---
title: "Homogeneous pipe"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Homogeneouspipe.htm"
toc_path: "Modelling, data and results|Lines|Homogeneous pipe"
source_hash: "pages/732163726718410a6eb628de5610dc006ee1663a.html"
topics: [homogeneous pipe, line type wizard, material density, Young's modulus, Poisson ratio, axial stiffness, bending stiffness, torsional stiffness, mass per unit length, outer diameter, inner diameter, wall thickness]
entities_referenced: [HomogeneousPipe, LineType]
concepts_referenced: [homogeneous pipe category, general category line type, axial stiffness, bending stiffness, torsional stiffness, shear modulus, second moment of area, polar moment of inertia, stress diameters, stress loading factors]
related_pages: ["Homogeneouspipe,Data.md", "Linetypewizard.md", "Linetypes,Data.md"]
last_ingested: "2026-05-05"
---
# Homogeneous pipe

## Summary
This page describes how the line type wizard derives line type properties for a pipe constructed from a single homogeneous material (such as a steel riser). It creates data for a general category line type. The page provides the complete set of derivation equations for mass per unit length, outer/inner diameters, contact diameters, axial stiffness, bending stiffness, torsional stiffness, stress diameters, and stress loading factors. Note that if modelling a homogeneous pipe, it is usually more effective to use the homogeneous pipe category directly in OrcaFlex.

## Key Content

### Overview

The line type wizard for homogeneous pipe creates data for a general category line type with properties appropriate for a pipe constructed from a single homogeneous material, such as a steel riser.

> **Note:** If you are modelling a homogeneous pipe then it is usually more effective to do so directly in OrcaFlex with a line type of the homogeneous pipe category.

*(Figure: Homogeneous pipe)*

### Notation

Using the following notation for the input data:

$$
\begin{align*}
\rho &= \text{material density} \\
E &= \text{Young's modulus} \\
\nu &= \text{Poisson ratio} \\
O\!D &= \text{outer diameter} \\
t &= \text{wall thickness}
\end{align*}
$$

and calculating the value

$$
I\!D = O\!D-2t
$$

for the inner diameter, we derive the line type properties as follows.

### Mass per Unit Length

Mass per unit length is calculated as

$$
\rho\ \frac{\pi}{4} \left( O\!D^2 - I\!D^2 \right)
$$

### Outer and Inner Diameters

The line type outer and inner diameters are simply $O\!D$ as given and $I\!D$ as calculated, respectively.

### Contact Diameters

The line type contact diameters are set to '~'.

### Axial Stiffness

The line type axial stiffness is given by

$$
\begin{aligned}
\text{axial stiffness} &= EA \\
&= E\ \frac{\pi}{4} \left( O\!D^2 - I\!D^2 \right)
\end{aligned}
$$

since $A$ is the cross sectional area.

### Bending Stiffness

The line type bending stiffness is given by

$$
\text{bending stiffness} = EI
$$

where $I$ is the second moment of area, about an axis in the plane of the cross section through the centroid (e.g. NN'), so

$$
\text{bending stiffness} = E\ \frac{\pi}{64} \left( O\!D^4 - I\!D^4 \right)
$$

### Compression is Limited

As the bending stiffness is significant, compression _is_ limited.

### Torsional Stiffness

The torque experienced by a pipe of length $l$ when twisted through an angle $\theta$ is given by

$$
\text{torque} = \frac{G\theta}{l}\,J
$$

where $J$ is the second moment of area about the axial axis OO' (often called the polar moment of inertia) and $G$ is the shear modulus (or modulus of rigidity). For homogeneous pipes, $J = 2I$; $G$ is calculated as

$$
G = \frac{E}{2(1+\nu)}
$$

The torsional stiffness, representing the torque resisting a twist of 1 radian, per unit length, is therefore given by

$$
\text{torsional stiffness} =
\frac{E}{2(1+\nu)}\ \frac{\pi}{32} \left( O\!D^4 - I\!D^4 \right)
$$

### Stress Outer and Inner Diameters

The line type stress diameters are set to '~', since they are the same as the pipe diameters.

### Stress Loading Factors

These are set to one, as a simple homogeneous pipe carries all the loads.

## Cross-References
- Line type wizard: references [[Linetypewizard.md|line type wizard]]
- Line types data form (category): references [[Linetypes,Data.md#LineTypeCategory]]
- Modelling nonlinear homogeneous pipes: references `Modellingnonlinearhomogeneouspipes.htm`
- Homogeneous pipe data (wizard input): references [[Homogeneouspipe,Data.md|input data]]
- Line type geometry, mass, expansion data (diameters): references `Linetypes,Geometry,massexpansiondata.htm`
- Line type contact data: references `Linetypes,Contactdata.htm`
- Line type structure data (axial stiffness, bending stiffness, torsional stiffness): references `Linetypes,Structuredata.htm`
- Line type stress data (stress diameters): references `Linetypes,Stressdata.htm`
