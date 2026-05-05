---
title: "Drag Chain"
product: "OrcaFlex"
type: entity
category: "object"
topics: ["attachment", "drag-chain", "towed-systems", "seabed-interaction", "drag-coefficients", "incidence-angle", "catenary"]
source_pages:
  - "orcaflex/source-summaries/Attachments,Dragchains.md"
  - "orcaflex/source-summaries/Attachments,Dragchaintypepropertiesreport.md"
  - "orcaflex/source-summaries/Dragchainresults.md"
related_entities:
  - "orcaflex/entities/Line.md"
  - "orcaflex/entities/Clump.md"
  - "orcaflex/entities/3DBuoy.md"
related_concepts:
  - "orcaflex/concepts/drag-chain-theory.md"
---
# Drag Chain

## Overview

A drag chain is an attachment to a [[Line.md|Line]] that models a straight chain hanging down from the line in a catenary configuration. It applies weight, buoyancy, and fluid drag forces to the node to which it is attached, but does not contribute added mass effects. The attachment is placed at a specific arc length along the line and inherits all its physical properties from a named drag chain type defined on the attachment types form.

Drag chains are particularly important for modelling towed systems, where a chain is suspended beneath a towed line. As the towing speed increases, the chain swings to a greater angle from the vertical, changing the direction and magnitude of the hydrodynamic forces transmitted to the line.

## Purpose and Typical Use

Drag chains are used whenever a suspended chain catenary is attached to a line and its weight, buoyancy, and drag influence on the line's dynamics must be captured. Common applications include:

- **Towed arrays**: Modelling stabiliser chains or depressor chains hanging from towed cables.
- **Mooring accessories**: Representing chain weights or clump chains that hang from mooring lines at intermediate points.
- **Seabed interaction testing**: Simulating partial grounding of hanging chains when the line approaches the seabed.

Drag chains differ from [[Clump.md|Clumps]] in that they are distributed (a length of chain hanging vertically) rather than a concentrated mass, and their drag coefficients are defined as a function of incidence angle rather than as fixed per-axis values. They also interact with the seabed through a simple support and friction model.

## Key Properties

All properties are defined on the drag chain type and are inherited by each drag chain attachment instance.

### Geometry and Mass

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Length | Real | Length of the drag chain | Yes | -- |
| Effective diameter | Real | Diameter of cylinder with same displaced mass per unit length | Yes | -- |
| Mass per unit length | Real | Uniformly distributed mass along the chain | Yes | -- |

### Seabed Interaction

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Friction coefficient | Real or `~` | Coefficient of friction for seabed contact; set to `~` to inherit the node's axial friction coefficient | Yes | -- |

### Drag Coefficients

Drag coefficients are specified as a table of normal drag coefficient $\C{Dn}$ and axial drag coefficient $\C{Da}$ as functions of the incidence angle $\alpha$ between the relative velocity vector and the drag chain axis:

| Incidence angle $\alpha$ | Interpretation |
|--------------------------|----------------|
| $0°$ | Flow axially along the drag chain |
| $90°$ | Flow normal to the drag chain |

Linear interpolation is used between tabulated angles. Symmetry is applied to obtain coefficients for angles outside 0--90 degrees.

### Drawing

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Pen | Pen reference | Drawing pen used to render drag chains of this type | Yes | -- |

### Derived Properties

The drag chain type properties report computes volume, weight, buoyancy, submerged weight, total mass, displaced mass, and submerged mass from the inputs above.

## Results

The following results are available for each drag chain attachment:

| Result | Description |
|--------|-------------|
| Azimuth and declination | Orientation of the drag chain relative to global axes |
| Supported length | Length of chain deemed supported by the seabed |
| Hanging length | Length of chain not in seabed contact (supported + hanging = total length) |
| Drag force (magnitude) | Total hydrodynamic drag force including both axial and normal components |
| Axial drag force | Component of drag force axial to the drag chain |
| Normal drag force | Component of drag force normal to the drag chain |
| Horizontal drag force | Horizontal component of drag force |
| Vertical drag force | Vertical component (positive = upwards) |

## Gotchas and Notes

- **No added mass**: Drag chains contribute weight, buoyancy, and drag, but not added mass. Do not rely on drag chains alone to represent hydrodynamic inertia effects.
- **Monotonic normal drag condition**: For physically realistic behaviour, the normal drag force should increase monotonically as incidence angle $\alpha$ increases from 0 to 90 degrees. This requires $\frac{d\C{Dn}}{d\alpha} > -2 \C{Dn} / \tan(\alpha)$. OrcaFlex warns if tabulated coefficients violate this condition.
- **Simple seabed model**: Seabed interaction is a simple support reaction and friction force model -- it does not model trenching, soil suction, or dynamic soil response.
- **Friction coefficient inheritance**: Setting the friction coefficient to `~` causes the drag chain to use the attached node's axial friction coefficient. If the node's axial friction differs from the desired chain friction, specify an explicit value.
- **Type-based inheritance**: Drag chain types are shared across multiple attachment instances. Changing a drag chain type definition affects all lines that reference it.
- **No moment arm**: The drag chain does not apply a moment to the connecting node; only forces are transferred. The chain's offset from the line centreline is not modelled in force application.

## See Also

- [[Line.md|Line]] -- the line object to which drag chain attachments are connected
- [[Clump.md|Clump]] -- alternative attachment for concentrated mass/weight at a point
- [[3DBuoy.md|3D Buoy]] -- independently moving buoy that experiences similar forces
- [[FlexJoint.md|Flex Joint]] -- another line attachment type for rotational stiffness
- [[Stiffener.md|Stiffener]] -- attachment for bend stiffener modelling
- [[BendRestrictor.md|Bend Restrictor]] -- conceptual umbrella for bend control devices
