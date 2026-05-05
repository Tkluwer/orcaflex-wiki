---
title: "Line With Floats"
product: "OrcaFlex"
type: entity
category: "object"
topics: [line with floats, buoyancy modules, smeared properties, float pitch, drag coefficients, added mass coefficients, line type wizard]
source_pages:
  - "Linewithfloats.md"
  - "Linewithfloats,Data.md"
  - "Linewithfloats,Addedmasscoefficients.md"
  - "Linewithfloats,Axialdragcoefficient.md"
  - "Linewithfloats,Massperunitlength.md"
  - "Linewithfloats,Normaldragcoefficient.md"
  - "Linewithfloats,Outer,innerandcontactdiameters.md"
  - "Linewithfloats,Propertiesofbaselinetype.md"
  - "Linewithfloats,Propertiesofthefloats.md"
  - "Linewithfloats,Stressdiametersandallowablestress.md"
related_entities:
  - "LineType.md"
  - "Line.md"
related_concepts:
  - "linetypewizard.md"
---
# Line With Floats

## Overview

A line with floats is a derived line type in OrcaFlex that models a base line fitted with regularly spaced buoyancy modules (or weighted elements) using a **smeared properties** approach. Rather than attaching discrete buoyant clumps at individual points along the line -- which requires adding and removing clumps whenever the segmentation changes -- the float properties (mass, buoyancy, drag, added mass) are spread uniformly over the float pitch. The result is an equivalent isotropic circular cross-section line type that experiences the same net forces per unit length as the original line-plus-floats assembly.

The line type wizard automates the derivation, taking a base line type and a set of float properties as input and producing a single combined [[LineType.md|line type]]. The approach works equally well for regularly weighted sections: OrcaFlex does not require "floats" to have positive buoyancy.

## Purpose and Typical Use

Use a line with floats when modelling:

- **Risers with buoyancy modules** distributed along their length to reduce top tension
- **Umbilicals or flexibles** with distributed buoyancy for lazy-wave or lazy-S configurations
- **Mooring lines** with regularly spaced weight elements or buoyancy sections
- **Any line section** where point masses or clumps repeat at constant pitch

The smeared approach is preferred over discrete clump attachments when the number of floats is large (making individual clump placement tedious) or when the line segmentation in the buoyed region may change during design iterations (since clump positions are tied to arc length and must be re-specified after re-segmentation).

## Key Properties

### Wizard Input Data

The line type wizard requires ten data items:

| Name | Description |
|------|-------------|
| Base Line Type | The underlying [[LineType.md]] onto which floats are attached |
| Float Diameter | Outside diameter of each float (must exceed base type OD) |
| Float Length | Axial length of each float |
| Float Pitch | Average spacing between float centres, $s_f$ |
| Float Material Density | Density of the float material (excluding hardware) |
| Float Hardware Mass | Extra mass from clamps, bolts, and fixing mechanisms, $m_h$ |
| Float Normal Drag Coefficient | Drag coefficient for flow normal to the line, $C_{\mathrm{Dn}f}$ |
| Float Axial Form Drag Coefficient | Drag from the projected annulus area on the float end, $C_{\mathrm{Da}f1}$ |
| Float Axial Skin Drag Coefficient | Drag from skin friction along the float surface, $C_{\mathrm{Da}f2}$ |
| Float Normal Added Mass Coefficient | Added mass for normal flow, $C_{\mathrm{an}f}$ |
| Float Axial Added Mass Coefficient | Added mass for axial flow, $C_{\mathrm{aa}f}$ |

### Base Line Type Properties

The base line type is the line without floats, assumed to have a circular cross section. It may be of either the [[LineType.md|homogeneous pipe or general category]]. Its key properties use the notation:

$$\begin{align*}
O\!D_l &: \text{outer diameter} \\
I\!D_l &: \text{inner diameter} \\
m_l &: \text{mass per unit length} \\
d_{\mathrm{n}l} &: \text{normal drag diameter} \\
d_{\mathrm{a}l} &: \text{axial drag diameter} \\
C_{\mathrm{Dn}l} &: \text{normal drag coefficient (homogeneous pipe)} \\
C_{\mathrm{Da}l} &: \text{axial drag coefficient} \\
C_{\mathrm{an}l}, C_{\mathrm{ax}l}, C_{\mathrm{ay}l} &: \text{normal added mass coefficients} \\
C_{\mathrm{aa}l} &: \text{axial added mass coefficient}
\end{align*}$$

Normal added mass coefficients are commonly taken as 1.0 for circular sections; the axial added mass coefficient is commonly zero.

### Float Properties

The floats are assumed to be short cylinders fitted coaxially on the line at constant spacing $s_f$. Key float notation:

$$\begin{align*}
l_f &: \text{float length} \\
d_f &: \text{float diameter} \\
\rho_f &: \text{float material density}
\end{align*}$$

The volume and mass of each individual float are:

$$v_f = \frac{\pi}{4} \left(d_f^2 - O\!D_l^2\right) l_f$$

$$m_f = v_f \rho_f + m_h$$

### Derived Properties

**Mass per unit length**: The base line mass plus each float's mass smeared over the pitch:

$$m = m_l + \frac{m_f}{s_f}$$

**Outer diameter**: Derived from the volume per unit length of the combined system. Equating the volume of the derived line type to that of the base line type plus floats:

$$O\!D = \left(O\!D_l^2 + \frac{4}{\pi}\frac{v_f}{s_f}\right)^{1/2}$$

**Inner diameter**: Unaffected by floats; equal to that of the base line type.

**Outer contact diameter**: Set to the float diameter $d_f$, enabling float clearance reporting through line contact clearance results. The inner contact diameter remains that of the base line type.

**Normal drag coefficients**: The total normal drag force per unit length is decomposed into float and exposed-line contributions. For a homogeneous pipe base line type (isotropic drag):

$$\C{Dx} = C_{\mathrm{Dn}f} \frac{d_f l_f}{d_{\mathrm{n}l} s_f} + C_{\mathrm{Dn}l} \frac{(s_f-l_f)}{s_f}$$

with $\C{Dy} =\ \sim$ (isotropic). For a general category base line type, the same formula applies with $C_{\mathrm{Dx}l}$ replacing $C_{\mathrm{Dn}l}$, and $\C{Dy}$ is derived similarly using $C_{\mathrm{Dy}l}$. If the base line type has drag that varies with Reynolds number, the same blending formulae are applied to each point in the variable data set.

**Axial drag coefficient**: The derived line's axial drag per unit length is due solely to skin friction on the derived line. However, decomposing into float and exposed-line contributions reveals an additional form drag component from the exposed annulus on each float end:

$$\C{Da} = \frac{1}{d_{\mathrm{a}l} s_f} \left\{ C_{\mathrm{Da}f1} \frac14 \left(d_f^2 - O\!D_l^2\right) + C_{\mathrm{Da}f2} d_f l_f + C_{\mathrm{Da}l} d_{\mathrm{a}l} (s_f-l_f) \right\}$$

**Added mass coefficients**: Derived analogously to the drag coefficients, using the reference volume of the derived line type and the density of seawater. For normal flow, the formulae parallel those for normal drag, substituting added mass coefficients for drag coefficients. For a homogeneous pipe base line type:

$$\C{ax} = C_{\mathrm{an}f} \frac{d_f^2}{O\!D^2} \frac{l_f}{s_f} + C_{\mathrm{an}l} \frac{O\!D_l^2}{O\!D^2} \frac{s_f-l_f}{s_f}$$

with $\C{ay} =\ \sim$. For a general category base type, $\C{ax}$ and $\C{ay}$ use the corresponding $x$ and $y$ added mass coefficients from the base line.

The axial added mass coefficient follows the same weighted-area pattern:

$$\C{aa} = C_{\mathrm{aa}f} \frac{d_f^2}{O\!D^2} \frac{l_f}{s_f} + C_{\mathrm{aa}l} \frac{O\!D_l^2}{O\!D^2} \frac{s_f-l_f}{s_f}$$

**Unaffected properties** (inherited directly from the base line type):

- Axial stiffness and bending stiffness
- Compression is limited
- Allowable tension and minimum bend radius
- Torsional stiffness
- Stress diameters and allowable stress (the base line type is the load-bearing element)

## Relationships

- **References**: [[LineType.md]] as the base line type onto which floats are mounted
- **Produces**: a derived [[LineType.md]] combining base line and float properties
- **Used by**: [[Line.md]] sections that represent the buoyed region of a line
- **Created by**: the line type wizard
- **Alternative to**: discrete buoyant clumps attached at individual points

## Common Workflows

1. **Model a riser buoyancy section**: Identify the base line type for the riser, define the float geometry and hydrodynamic coefficients, run the line type wizard to produce a combined line type, then assign that derived type to a line section of length $n\,s_f$ (where $n$ is the number of floats).
2. **Iterate on float pitch**: Change the float pitch input to the wizard and regenerate the derived line type -- no need to reposition individual clumps.
3. **Check float clearance**: Use the line contact clearance result, which uses the outer contact diameter (set to $d_f$), to verify that floats do not interfere with adjacent structures.

## Gotchas and Notes

- **The wizard values are based on current best practice**, but more specific project data should be used where available. The smeared approach is an engineering approximation.
- **The buoyed section length is $n\,s_f$**, which is slightly longer than the distance from the start of the first float to the end of the last float, because each float is smeared equally both ways from its centre.
- **Floats do not need positive buoyancy**. The same approach works for weighted sections (e.g. chain with added weight collars).
- **Float diameter must exceed the base line type's outer diameter** -- the wizard enforces this, as the derived outer diameter and contact diameter depend on the float geometry.
- **Variable drag data (Reynolds-number dependent) is handled** by applying the blending formulae to each point in the base variable data set, producing a new variable data set for the derived line type.
- **The base line type drives structural capacity**: axial stiffness, bending stiffness, torsional stiffness, allowable stress, and stress diameters are all taken from the base line type, since it is the load-bearing element.

## See Also

- [[LineType.md]] -- The line type object, covering both homogeneous pipe and general categories
- [[Line.md]] -- Lines, to which the derived line type is assigned
- [[Linetypewizard.md]] -- The wizard that automates the smeared-property derivation
- [[HomogeneousPipe.md]] -- Another wizard-derived line type for single-material pipes
