---
title: "Support"
product: "OrcaFlex"
type: entity
category: "object"
topics: ["support", "line-contact", "cylinder", "stinger", "pipe-lay", "contact-model", "support-type", "simple-geometry", "explicit-geometry", "desired-side", "friction", "normal-stiffness", "shear-stiffness"]
source_pages:
  - "orcaflex/source-summaries/Supports,Data.md"
  - "orcaflex/source-summaries/Supports,Modelling.md"
  - "orcaflex/source-summaries/Supports,Supporttypedata.md"
  - "orcaflex/source-summaries/6Dbuoys,Supports.md"
  - "orcaflex/source-summaries/Vesseldata,Supports.md"
related_entities:
  - "../entities/Vessel.md"
  - "../entities/6DBuoy.md"
  - "../entities/Line.md"
related_concepts: []
---
# Support

## Overview

A Support in OrcaFlex is a collection of rigid cylinders fixed to a Vessel or 6D Buoy (the "owner") that contact and guide specified lines. Each support is composed of one or more support cylinders, whose geometry and physical properties are defined by a Support Type. The supports facility is primarily designed for modelling pipe lay stingers -- the structures on the stern of a pipe-lay vessel that support the pipeline as it leaves the vessel -- but is equally applicable to any scenario where lines must be routed over or around rigid cylindrical structures attached to a floating body. Common examples include fairleads, roller boxes, chutes, and guide frames.

The key conceptual element is the **support cylinder**: an infinitely long cylinder (for contact purposes) that interacts with a supported line at a single point of closest approach. Each cylinder has a **desired side** -- the region of space on the positive side of the cylinder's $y$-axis -- which directs static convergence towards the intended equilibrium position. This desired-side mechanism, combined with the infinite cylinder treatment, makes the supports contact model both robust and efficient.

Support geometry can be defined through either a **simple** specification (rapid setup along a curved path, ideal for basic stingers) or an **explicit** specification (full control over individual support positions and orientations via user-defined coordinate systems, enabling detailed and arbitrarily arranged support models).

## Purpose and Typical Use

Supports are used whenever you need rigid cylindrical surfaces on a moving body to guide, support, or constrain lines:

- **Pipe lay stingers**: The canonical use case. Roller boxes and support cylinders on a stinger guide the pipeline from the vessel to the seabed during S-lay, J-lay, or reel-lay operations.
- **Fairleads and chutes**: Guide mooring lines or risers as they pass over the side of a vessel.
- **Line routing over vessel structures**: Prevent lines from passing through vessel hull or deck structures by defining supports at the relevant positions.
- **Static convergence aids**: The desired side mechanism directs the supported line towards a known contact configuration, making convergence to the desired equilibrium very robust even from poor initial positions.

Supports are distinct from the general line contact model (which models contact between pairs of lines) and from Morison Elements (which attract hydrodynamic loads but do not provide contact constraints). Supports provide a rigid contact surface; they do not deform under load and their positions are entirely determined by the owner's motion.

## Key Properties

### Support Data Form

The supports data are defined on the supports page of the owner's (Vessel or 6D Buoy) data form.

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Supported lines | set of Line references | Lines that the supports will interact with | Yes | -- |
| Release at start of stage | integer or ~ | Stage number at which supports become inactive; ~ means never release | No | ~ |
| Geometry specification | enum | **Simple** (along a user-defined support path) or **Explicit** (individual positions in user-defined coordinate systems) | Yes | -- |
| Support path origin -- position | length (x, y, z) | Position of the support path origin relative to the owner origin, in owner axes | Simple only | -- |
| Support path origin -- orientation | angle (azimuth, declination, gamma) | Orientation of the support path origin axes relative to owner axes | Simple only | -- |
| Support path sections | table | Each row: **length** and **bend radius** (infinity = straight, positive = clockwise curve about path origin $y$-axis, negative = anticlockwise) | Simple only | -- |
| Supports table | table | Each row: **support type** and **arc length** (position along path) and **z offset** (normal offset from the path) | Simple only | -- |
| Draw support path | boolean | Whether to draw the support path in wire frame view | Simple only | false |
| Coordinate systems | table | User-defined coordinate systems (name, position, orientation relative to owner axes) | Explicit only | -- |
| Support coordinates | table | Each row: support number, **coordinate system**, **position** (relative to coordinate system), **orientation** (azimuth, declination, gamma relative to coordinate system), and **support type** | Explicit only | -- |

### Simple Geometry

In simple geometry, supports are positioned along a user-defined support path. The path starts at the support path origin and is built from consecutive sections defined by length and bend radius. Supports are placed at specified arc lengths along the path, with optional $z$ offsets perpendicular to the path. This method allows rapid setup of basic stinger configurations but restricts supports to the plane of the path and does not allow independent orientation control.

### Explicit Geometry

Explicit geometry provides full control. User-defined coordinate systems are positioned and oriented relative to the owner, and each individual support is then positioned relative to a chosen coordinate system. Multiple supports can reference the same coordinate system, allowing groups of supports to be moved or rotated en bloc. This method supports arbitrary 3D arrangements and is suitable for detailed stinger models with independently oriented roller boxes.

### Support Type Data

A Support Type defines the geometry and physical properties of the support cylinders that comprise a single support.

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Normal stiffness | force/length or variable data | Linear stiffness value, or nonlinear table of reaction force vs penetration depth | Yes | -- |
| Shear stiffness | force/length or ~ | Used for friction calculation; 0 disables friction; ~ uses normal stiffness value | Yes | 0 |
| Diameter | length | Contact diameter of the support cylinders | Yes | -- |
| Geometry | enum | Flat, V-shaped, U-shaped, or User-specified | Yes | -- |
| Length | length | Length of support cylinder(s) -- varies by geometry form | Depends on form | -- |

**Geometry forms**:

1. **Flat**: A single support cylinder along the support $y$-axis direction. Data: **Length**.
2. **V-shaped**: Two support cylinders forming a V. Data: **Length** and **Angle** (angle between cylinder axes and support $y$-axis; the V opening angle is twice this value).
3. **U-shaped**: Three cylinders -- one horizontal along $y$ and two vertical along $z$. Data: **Horizontal length** (separation between vertical cylinder $z$-axes) and **Vertical length**.
4. **User-specified**: An arbitrary number of cylinders. Defined via a **support segments** table. The first segment is a single horizontal cylinder along the support $y$-axis direction. Each subsequent segment represents a pair of cylinders symmetric about the support $z$-axis, defined by **length** and **angle change** (direction change in the support $yz$-plane from the previous segment). Set the first segment length to zero to omit the horizontal base.

## Relationships

- **[[../entities/Vessel.md|Vessel]]** -- A Vessel can be the owner of supports, hosting them rigidly on its hull or deck. This is the primary use case for pipe lay stingers.
- **[[../entities/6DBuoy.md|6D Buoy]]** -- A 6D Buoy can also be an owner of supports. The functionality is identical regardless of owner type.
- **[[../entities/Line.md|Line]]** -- Lines are the objects that supports contact. Each support cylinder computes a single point of closest approach to each supported line. Support reaction forces are applied to the line at that point.

Supports contain a set of support cylinders (defined by the Support Type). They are contained by their owner (Vessel or 6D Buoy). Supports reference support types for their geometry and stiffness properties.

## Gotchas and Notes

### Desired Side and Convergence

The **desired side** -- the region above the support cylinder's $xz$-plane in the positive $y$-axis direction -- is the key to support convergence robustness. If a line ends up on the wrong side of a cylinder during statics, the desired side mechanism treats it as having penetrated through the cylinder and applies a reaction force along the penetration line, pulling it to the correct side. Ensure support cylinder $y$-axes point in the direction of expected reaction forces.

### Infinite Contact Length

Support cylinders are drawn with their finite length, but for contact calculation purposes they are treated as being of **infinite extent** in the axial direction. This prevents lines from slipping off the ends of cylinders during convergence. The **support off-end contact distance** result allows you to check whether contact is occurring beyond the physical cylinder length -- if this value is large, consider adjusting support geometry.

### Single Contact Point Per Cylinder

For each support cylinder and supported line pair, OrcaFlex calculates only a **single** point of closest approach. A line cannot contact a cylinder more than once -- it cannot be doubled back and laid over the same cylinder in two places. If you need multiple contact points on the same side of a structure, use multiple cylinders.

### Spline Extrapolation at Line Ends

If the point of closest approach falls beyond the supported line end, the line spline is extrapolated as a straight line in the end node's $z$-axis direction. Contact is deemed not to exist if the closest approach lies beyond the line end by more than one support cylinder radius. If beyond the end by less than one radius, the contact force is linearly scaled from zero to full value over that distance.

### Friction

Friction on supports requires non-zero shear stiffness and friction coefficient data. Supports define both **axial friction** (resisting sliding along the cylinder axis) and **normal friction** (resisting sliding that would drag a line over or around a support).

### Convergence and Contact Load Distribution

The line contact documentation notes that spline contact load distribution can sometimes cause difficult simulation convergence. The same situation can affect supported lines in contact with supports. If convergence problems arise, review the contact stiffness values and consider increasing the density of nodes near the contact region.

### Simple vs Explicit Geometry

Simple geometry is fast for basic stingers but limits support orientations (they follow the path curvature) and positions (restricted to the path plane). Explicit geometry removes these limitations but requires more data entry. The **support geometry table** button reports all support positions and orientations relative to both the owner axes and (for simple geometry) the support path origin axes, which helps verify the arrangement.

## See Also

- [[../entities/Vessel.md]] -- the primary owner of supports, typically a pipe-lay vessel
- [[../entities/6DBuoy.md]] -- alternative owner for supports
- [[../entities/Line.md]] -- lines are the objects supported and guided by supports
- [[Supports,Modelling.md|Supports: Modelling]] -- detailed contact model and geometry specification methods
- [[Supports,Supporttypedata.md|Supports: Support type data]] -- complete support cylinder geometry and property reference
