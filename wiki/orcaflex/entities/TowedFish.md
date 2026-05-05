---
title: "Towed Fish"
product: "OrcaFlex"
type: entity
category: "object"
topics: ["towed-fish", "6d-buoy", "stacked-buoy", "cylinder-stack", "horizontal-axis", "towed-equipment", "morisons-equation", "added-mass", "damping", "drag", "munk-moment", "slam-force", "cross-flow-principle"]
source_pages:
  - "orcaflex/source-summaries/6Dbuoys.md"
  - "orcaflex/source-summaries/6Dbuoys,Sparbuoyandtowedfishproperties.md"
  - "orcaflex/source-summaries/6Dbuoytheory,Overview.md"
  - "orcaflex/source-summaries/6Dbuoytheory,Sparbuoyandtowedfishaddedmassanddamping.md"
  - "orcaflex/source-summaries/6Dbuoytheory,Sparbuoyandtowedfishdrag.md"
  - "orcaflex/source-summaries/6Dbuoys,Commondata.md"
related_entities:
  - "../entities/6DBuoy.md"
  - "../entities/SparBuoy.md"
  - "../entities/Line.md"
  - "../entities/Wing.md"
related_concepts:
  - "../concepts/6dbuoy-theory.md"
---
# Towed Fish

## Overview

A Towed Fish is a hydrodynamic 6D Buoy subtype designed for modelling horizontally-oriented towed bodies. It is one of two **stacked buoy** types in OrcaFlex, identical in theory and property structure to the Spar Buoy except for one key difference: the stack of coaxial cylinders representing the buoy geometry is laid out along the buoy local $x$-axis rather than the local $z$-axis.

This single difference makes the Towed Fish the natural choice for equipment towed behind survey vessels -- streamer depth controllers (birds), towed instrument packages, side-scan sonar bodies, and other horizontally-oriented underwater vehicles. Like the Spar Buoy, it models surface-piercing effects per-cylinder using the instantaneous water surface, and calculates added mass, damping, drag, and slam forces separately for each cylinder using Morison's equation and the cross-flow principle.

The Towed Fish shares all property data forms with the Spar Buoy. The only theoretical difference is that wherever the Spar Buoy documentation refers to the $z$-direction as axial ("parallel to the cylinder axis"), the Towed Fish uses the $x$-direction instead, and the normal direction equations for the $x$ and $z$ components are correspondingly swapped.

## Purpose and Typical Use

Towed Fish are used for modelling subsea equipment that is primarily horizontal and either towed or self-propelled in near-horizontal attitudes:

- **Streamer depth controllers** (birds) -- devices attached to seismic streamers that control depth and lateral position
- **Towed instrument packages** -- side-scan sonar fish, magnetometer fish, and other survey sensors
- **Towed underwater vehicles** -- bodies designed for straight-line towing where the body's long axis aligns with the direction of tow
- **Horizontally-oriented cylindrical structures** -- any pipe-like body whose principal axis should be horizontal by default

For vertically-oriented axisymmetric bodies (CALM buoys, SPAR platforms, discus buoys), use the Spar Buoy instead. For abstract geometry where detailed surface-piercing is not needed, use the Lumped Buoy.

## Key Properties

### Geometry

The geometry of a Towed Fish is identical to that of a Spar Buoy, except the symmetry axis is the buoy local $x$-axis rather than the $z$-axis. Cylinder 1 is at the most negative $x$ end of the stack.

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Stack base centre (x, y, z) | length | Centre of the base of the stack, relative to buoy axes | Yes | -- |
| Number of cylinders | integer | Number of cylinders in the stack | Yes | -- |
| Outer diameter (per cylinder) | length | Outer diameter of each cylinder | Yes | -- |
| Inner diameter (per cylinder) | length | Inner diameter; > 0 makes cylinder hollow (free-flooding) | Yes | 0 |
| Length (per cylinder) | length | Length of each cylinder along the stack axis | Yes | -- |

Cylinders are numbered backwards along the $x$-axis, with cylinder 1 at the most negative $x$ end.

### Added Mass and Damping

The added mass and damping specification method mirrors the Spar Buoy. Only the **values for each cylinder** mode is available; the RAOs and matrices mode is exclusive to the Spar Buoy.

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Added mass and damping data | enum | Values for each cylinder (only option) | Yes | Values for each cylinder |

Per-cylinder coefficients distinguish between the normal and axial directions. For a Towed Fish, the axial direction is the $x$-direction and the normal directions are the $y$ and $z$ directions:

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Normal added mass coefficient, Ca | dimensionless or variable | Added mass coefficient for flow normal to cylinder axis ($y$ and $z$); can be constant or variable | Yes | -- |
| Axial added mass coefficient, Ca | dimensionless | Added mass coefficient for flow parallel to cylinder axis ($x$); constant only | Yes | -- |
| Normal added inertia coefficient, Cm | dimensionless | Fluid inertia coefficient normal to axis; ~ = 1+Ca | No | ~ |
| Axial added inertia coefficient, Cm | dimensionless | Fluid inertia coefficient parallel to axis; ~ = 1+Ca | No | ~ |
| Normal added moment of inertia | mass.length^2 | Added moment of inertia for rotation normal to cylinder axis | No | 0 |
| Axial added moment of inertia | mass.length^2 | Added moment of inertia for rotation about cylinder axis | No | 0 |
| Normal unit damping force | force/(length/s) | Damping force per unit velocity normal to cylinder axis | No | 0 |
| Axial unit damping force | force/(length/s) | Damping force per unit velocity parallel to cylinder axis | No | 0 |
| Normal unit damping moment | moment/(rad/s) | Damping moment per unit angular velocity normal to axis | No | 0 |
| Axial unit damping moment | moment/(rad/s) | Damping moment per unit angular velocity about axis | No | 0 |

The theoretical formulation is identical to the Spar Buoy, with the $x$ and $z$ subscripts interchanged. Where the Spar Buoy uses $\Ca$ (normal) for $x$ and $y$ and $\Caa$ (axial) for $z$, the Towed Fish uses $\Ca$ (normal) for $y$ and $z$ and $\Caa$ (axial) for $x$.

### Drag and Slam (per cylinder)

Drag follows the cross-flow principle, with drag forces separated into normal and axial components. For a Towed Fish, normal drag acts in the $y$ and $z$ directions and axial drag in the $x$ direction.

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Normal drag area | area | Drag area for flow normal to cylinder axis | Yes | -- |
| Axial drag area | area | Drag area for flow parallel to cylinder axis | Yes | -- |
| Normal drag area moment | length^5 | Rectified third moment of drag area about normal axis | No | 0 |
| Axial drag area moment | length^5 | Rectified third moment of drag area about cylinder axis | No | 0 |
| Normal drag force coefficient | dimensionless | Drag force coefficient for normal direction | Yes | -- |
| Axial drag force coefficient | dimensionless | Drag force coefficient for axial direction | Yes | -- |
| Normal drag moment coefficient | dimensionless | Drag moment coefficient for normal direction | No | 0 |
| Axial drag moment coefficient | dimensionless | Drag moment coefficient for axial direction | No | 0 |
| Munk moment coefficient | dimensionless | Coefficient for Munk moment | No | 0 |
| Water entry slam coefficient | dimensionless or variable | Slam coefficient for water entry | No | 0 |
| Water exit slam coefficient | dimensionless or variable | Slam coefficient for water exit | No | 0 |

The Munk moment formulation is the same as for the Spar Buoy, with the flow angle $\alpha$ measured between the relative flow vector and the buoy $x$-axis (the cylinder axis). The moment acts to increase $\alpha$.

## Relationships

- **[[6DBuoy.md]]** -- Parent entity. Towed Fish inherits all 6D Buoy common data (mass, inertia, connection type, initial position/attitude, Wings, Supports, Morison Elements, Applied Loads, contact modelling, and all result categories).
- **[[SparBuoy.md]]** -- The sibling stacked buoy subtype. Identical theory, geometry definition, and property structure; the only difference is the cylinder stack axis ($x$ vs. $z$).
- **[[LumpedBuoy.md]]** -- The simplest 6D Buoy subtype with abstract geometry. Use when detailed per-cylinder hydrodynamics are not required.
- **[[Line.md]]** -- Towed fish are frequently connected to lines (streamers, tow cables). Lines can connect at offset positions on the buoy.
- **[[Wing.md]]** -- Wings can be attached to Towed Fish to model control surfaces and stabilising fins.

## Gotchas and Notes

### Axis Orientation is the Only Difference from Spar Buoy

All theory, data forms, and calculation methods are identical between Spar Buoy and Towed Fish. The only difference is that the cylinder stack axis is the buoy $x$-axis instead of the $z$-axis. This swaps the roles of the $x$ and $z$ axial/normal terms in all equations. If you are porting a Spar Buoy model to a Towed Fish for a horizontal application, you will need to interchange the $x$ and $z$ coefficients accordingly.

### No RAOs and Matrices Mode

The RAOs and matrices option for added mass and damping, which gives Spar Buoys limited diffraction analysis capability, is **not available** for Towed Fish. Towed Fish always use per-cylinder added mass and damping data. If you need diffraction-derived loads for a horizontal body, consider whether a Vessel object might be more appropriate.

### Variable Added Mass is Available

Like the Spar Buoy, the normal added mass coefficient $\Ca$ can be specified as variable data dependent on normalised submergence $\hovers$, generalised from DNV RP-H103. The same requirements apply: at least two data points, smallest $\hovers$ must be -1 with $\Ca=0$.

### Hollow Cylinder Behaviour

The same hollow cylinder rules apply as for Spar Buoys: trapped sea water contributes to inertia normal to the cylinder axis but not axially. For a Towed Fish, this means the trapped water contributes to inertia in the $y$ and $z$ directions but not in the $x$ direction (the tow direction).

### Munk Moment with Near-Axial Flow

For a Towed Fish being towed, the relative flow is likely to be primarily axial (along $x$). The Munk moment may be relevant for slender fish bodies with near-axial flow, but only when the body is fully submerged. For surface-piercing towed bodies, set the Munk moment coefficient to zero.

### Cylinder Numbering

As with Spar Buoys, cylinder numbering is backwards along the axis. For a Towed Fish, cylinder 1 is at the most negative $x$ end of the stack and appears at the bottom of the data form table.

## See Also

- [[6DBuoy.md]] -- Parent 6D Buoy entity with all common properties, Wings, Supports, and results
- [[SparBuoy.md]] -- Vertically-oriented stacked buoy; identical theory, different axis
- [[LumpedBuoy.md]] -- Simplest 6D Buoy with abstract geometry
- [[Line.md]] -- Lines that connect to towed fish (streamers, tow cables)
- [[Wing.md]] -- Control surfaces and stabilising fins for towed bodies
- [[../concepts/6dbuoy-theory.md]] -- Full theory of 6D Buoy hydrodynamics
