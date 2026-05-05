---
title: "Clump"
product: "OrcaFlex"
type: entity
category: "object"
topics: ["attachment", "clump", "concentrated-mass", "buoyancy", "drag", "added-mass", "surface-piercing"]
source_pages:
  - "orcaflex/source-summaries/Attachments,Clumps.md"
  - "orcaflex/source-summaries/Attachments,Clumptypepropertiesreport.md"
related_entities:
  - "orcaflex/entities/Line.md"
  - "orcaflex/entities/3DBuoy.md"
  - "orcaflex/entities/DragChain.md"
  - "orcaflex/entities/FlexJoint.md"
related_concepts:
  - "orcaflex/concepts/proportion-wet.md"
---
# Clump

## Overview

A clump is a concentrated attachment connected to a node on a [[Line.md|Line]] in OrcaFlex. It can be buoyant or heavy and represents a discrete body that experiences weight, buoyancy, drag, and added mass forces in the same way as a [[3DBuoy.md|3D buoy]], but instead of being free to move independently it is constrained to move with its connecting node. The forces acting on the clump are transferred to that node, so the clump adds to the mass, buoyancy, and hydrodynamic loading of the line at the attachment point.

A clump has only the three translational degrees of freedom ($X$, $Y$, $Z$) determined by the position of its connecting node. No rotational degrees of freedom are present, and no moment is applied to the connecting node by the clump. Each clump inherits its properties from a named clump type defined on the attachment types form.

## Purpose and Typical Use

Clumps are used where a concentrated mass or buoyancy element needs to be attached to a line at a specific point. Common applications include:

- **Subsea buoyancy modules**: Floats or buoyancy cans attached at intervals along a riser to reduce effective weight.
- **Clump weights**: Heavy concentrated masses to pull a line down at a particular location, or to provide a reaction point.
- **Mid-line floats**: Buoyant elements to support a line at a specified depth below the surface.
- **Instrument packages**: Simplified representation of sensors or devices attached to a mooring line.

For distributed hanging weights that include variable drag with incidence angle and seabed interaction, use a [[DragChain.md|Drag Chain]] instead. For bending-related attachments, see [[FlexJoint.md|Flex Joint]] and [[Stiffener.md|Stiffener]].

## Key Properties

All properties are defined on the clump type and inherited by each clump attachment instance.

### Geometry and Mass

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Mass | Real | Mass of the clump | Yes | -- |
| Volume | Real | Used to calculate buoyancy and added mass for each clump of this type | Yes | -- |
| Height | Real | Physical height of the clump, used for drawing and proportion-wet calculation | Yes | -- |
| Offset | Real | Vertical offset from the connecting node (positive = above, negative = below); non-editable when aligned with line axes | Yes | 0 |

### Orientation

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Align with | Choice | **Global axes**: clump local axes match global directions; **Line axes**: clump local axes match connecting node axes | Yes | Global axes |

When aligned with global axes, the clump is centred at the offset position above/below the connecting node and extends half its height above and below that point. When aligned with line axes, the clump is centred at the connecting node (offset forced to zero) and extends axially along the node's direction.

### Drag

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Drag coefficient ($x$, $y$, $z$) | Real or `~` | Drag coefficients in clump local axis directions; for isotropic types set $y$ to `~` (same as $x$) | Yes | -- |
| Drag area ($x$, $y$, $z$) | Real or `~` | Reference areas for drag calculation in each axis direction | Yes | -- |

The drag force in each component direction is:

$$f_{\mathrm{D}i} = -\PW\ \tfrac12\ \rho\ \C{Di} A_i v_i \lvert \vec{v} \rvert$$

where $\PW$ is the proportion wet, $\rho$ is water density, and $\vec{v}$ is the clump velocity relative to fluid velocity.

### Added Mass

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Added mass coefficient ($x$, $y$, $z$) | Real | Added mass coefficient in each axis direction | Yes | -- |

The added mass in each direction is $\mathrm{AM} = \PW\ \rho\ \Ca V$, where $V$ is the clump volume.

### Drawing

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Pen | Pen reference | Drawing pen used to render clumps of this type | Yes | -- |

### Derived Properties

The clump type properties report computes weight, buoyancy, submerged weight, mass, displaced mass, and submerged mass.

## Gotchas and Notes

- **No moments applied**: The clump applies forces but no moments to the connecting node. Offset and height are used only for buoyancy and hydrodynamic force calculation at the clump's $Z$-position, not for generating a moment arm.
- **Proportion wet at surface**: When a clump pierces the water surface, buoyancy and hydrodynamic forces are applied in proportion to the immersed length. Forces scale linearly with the proportion wet, not discontinuously.
- **Offset only vertical with global axes**: The offset is always vertical (global $Z$) when aligned with global axes. With line axes alignment, offset is forced to zero and the clump sits on the node.
- **Only three translational DOFs**: Clumps have no rotational degrees of freedom. Their orientation is either global axes or inherited from the connecting node's line axes.
- **Type-based inheritance**: Clump types are shared across multiple attachment instances. Modifying a clump type changes all clumps that reference it.
- **Distinction from drag chains**: Clumps are concentrated (point) attachments with fixed-axis drag coefficients and added mass. Drag chains are distributed (length-based) with incidence-angle-dependent drag and no added mass.

## See Also

- [[Line.md|Line]] -- the line object to which clump attachments are connected
- [[3DBuoy.md|3D Buoy]] -- similar force model but with independent motion (six degrees of freedom)
- [[DragChain.md|Drag Chain]] -- distributed hanging weight attachment with variable-incidence drag
- [[FlexJoint.md|Flex Joint]] -- line attachment for rotational stiffness
- [[Stiffener.md|Stiffener]] -- line attachment for bend stiffener modelling
