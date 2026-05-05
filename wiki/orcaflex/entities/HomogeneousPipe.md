---
title: "Homogeneous Pipe"
product: "OrcaFlex"
type: entity
category: "object"
topics: [homogeneous pipe, line type, material properties, stiffness derivation, steel, titanium, polyethylene, line type wizard]
source_pages:
  - "Homogeneouspipe.md"
  - "Homogeneouspipe,Data.md"
related_entities:
  - "LineType.md"
  - "Line.md"
related_concepts:
  - "linetypewizard.md"
---
# Homogeneous Pipe

## Overview

A homogeneous pipe is a line type category in OrcaFlex that models a pipe constructed from a single homogeneous material -- the canonical example being a steel riser. Rather than requiring the user to manually compute and enter all derived structural properties, the line type wizard takes a small set of fundamental material and geometry inputs and derives the complete set of line type data: mass per unit length, axial stiffness, bending stiffness, torsional stiffness, stress diameters, and stress loading factors. The resulting line type is stored in the [[LineType.md|general category]], but OrcaFlex also provides a dedicated homogeneous pipe category that applies these same derivations natively and is usually more effective for modelling homogeneous pipes directly.

The key insight is that for a single-material circular pipe, every structural property flows deterministically from just five numbers: material density $\rho$, Young's modulus $E$, Poisson ratio $\nu$, outer diameter $O\!D$, and wall thickness $t$.

## Purpose and Typical Use

Use a homogeneous pipe line type when modelling:

- **Steel risers** (drilling risers, production risers, export risers)
- **Steel pipelines** (flowlines, jumpers, spools)
- **Titanium risers** (high-strength, low-weight applications)
- **HDPE pipes** (high-density polyethylene, common in water injection or low-pressure lines)

The homogeneous pipe category is the simplest structural line type because it assumes the pipe is uniform, isotropic, and linear-elastic. If the pipe has a composite construction (e.g. unbonded flexible pipe with multiple helical layers), use the [[LineType.md|general category]] instead and enter each stiffness independently.

## Key Properties

### Wizard Input Data

The line type wizard requires five inputs, three material properties and two geometry parameters:

| Name | Symbol | Description |
|------|--------|-------------|
| Material | -- | Choice of Steel, Titanium, High Density Polyethylene, or User Specified |
| Material Density | $\rho$ | Density of the pipe material |
| Young's Modulus | $E$ | Ratio of tensile stress to tensile strain |
| Poisson Ratio | $\nu$ | Lateral strain as negative proportion of tensile strain |
| Outer Diameter | $O\!D$ | External diameter of the pipe cross section |
| Wall Thickness | $t$ | Radial thickness of the pipe wall |

### Standard Materials

The wizard offers three standard materials whose density, Young's modulus, and Poisson ratio are set automatically:

| Material | Density (typical) | Young's Modulus (typical) | Poisson Ratio (typical) |
|----------|-------------------|---------------------------|------------------------|
| Steel | ~7850 kg/m^3 | ~207 GPa | ~0.3 |
| Titanium | ~4500 kg/m^3 | ~110 GPa | ~0.3 |
| High Density Polyethylene | ~950 kg/m^3 | ~1 GPa | ~0.4 |

A **User Specified** material option allows entry of custom values for density, Young's modulus, and Poisson ratio.

### Derived Properties

The inner diameter is computed directly from geometry:

$$I\!D = O\!D - 2t$$

**Mass per unit length** is the material density times the cross-sectional area:

$$m = \rho\ \frac{\pi}{4} \left( O\!D^2 - I\!D^2 \right)$$

**Axial stiffness** (EA) uses the cross-sectional area $A$:

$$\text{axial stiffness} = EA = E\ \frac{\pi}{4} \left( O\!D^2 - I\!D^2 \right)$$

**Bending stiffness** (EI) uses the second moment of area $I$ about an axis in the plane of the cross section through the centroid:

$$\text{bending stiffness} = EI = E\ \frac{\pi}{64} \left( O\!D^4 - I\!D^4 \right)$$

Because the bending stiffness is significant, compression is limited for homogeneous pipes.

**Torsional stiffness** is derived from torque theory. The torque for a pipe of length $l$ twisted through angle $\theta$ is:

$$\text{torque} = \frac{G\theta}{l} J$$

where $J$ is the polar moment of inertia ($J = 2I$ for a homogeneous pipe) and $G$ is the shear modulus:

$$G = \frac{E}{2(1+\nu)}$$

The torsional stiffness (torque resisting a twist of 1 radian, per unit length) is therefore:

$$\text{torsional stiffness} = GJ = \frac{E}{2(1+\nu)}\ \frac{\pi}{32} \left( O\!D^4 - I\!D^4 \right)$$

Note that $E$, $\nu$, and the pipe geometry fully determine all three stiffnesses -- they cannot be set independently. If independent control of axial, bending, and torsional stiffness is needed, use a [[LineType.md|general category]] line type.

**Stress diameters** are set to '~' (meaning they equal the pipe outer and inner diameters). **Stress loading factors** are set to one, since a simple homogeneous pipe carries all the loads through its single material cross section. **Contact diameters** are also set to '~'.

## Relationships

- **Contained in**: [[LineType.md]] -- a homogeneous pipe is a category of line type, providing structural properties to any [[Line.md|Line]] that uses it
- **Created by**: the line type wizard, which automates the property derivation
- **Alternatives**: the general category line type, which allows independent specification of each structural property for composite or non-uniform constructions

## Common Workflows

1. **Create a steel riser line type**: Run the line type wizard, select Homogeneous Pipe, choose Steel, enter $O\!D$ and $t$. All derived properties are computed automatically.
2. **Check mass and stiffness**: Review the derived mass per unit length, EA, EI, and GJ against expected values for the steel grade and geometry.
3. **Assign to a line**: Create a [[Line.md|Line]], assign the new line type, and the line inherits all structural properties.

## Gotchas and Notes

- **Use the homogeneous pipe category directly** rather than the wizard-derived general category when possible. The dedicated category is more efficient and avoids the approximations inherent in general category data.
- **Compression is limited** by default because bending stiffness is present. This is physically appropriate for pipes but can affect convergence in large compression scenarios.
- **The polar moment $J = 2I$** only holds for thin-walled circular sections of homogeneous material. For thick-walled pipes the formula remains valid because the homogeneous material assumption preserves the relationship.
- **Poisson ratio affects torsional stiffness through the shear modulus $G$.** If you change $\nu$ without adjusting $E$, the axial and bending stiffnesses are unchanged but torsional stiffness changes.
- **User-specified material** requires you to provide all three material properties; there is no validation that the combination is physically realistic.

## See Also

- [[LineType.md]] -- The line type object that stores all structural, mass, and hydrodynamic properties
- [[Line.md]] -- The line object that references a line type and adds geometry, end connections, and attachments
- [[Linetypewizard.md]] -- The wizard that automates line type data creation for homogeneous pipe and other configurations
- [[LineWithFloats.md]] -- Another wizard-derived line type that combines a base line type with buoyancy floats
