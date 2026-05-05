---
title: "Spar Buoy"
product: "OrcaFlex"
type: entity
category: "object"
topics: ["spar-buoy", "6d-buoy", "stacked-buoy", "cylinder-stack", "surface-piercing", "axisymmetric", "morisons-equation", "added-mass", "damping", "drag", "RAOs", "variable-added-mass", "munk-moment", "slam-force", "hollow-cylinder"]
source_pages:
  - "orcaflex/source-summaries/6Dbuoys.md"
  - "orcaflex/source-summaries/6Dbuoys,Sparbuoyandtowedfishproperties.md"
  - "orcaflex/source-summaries/6Dbuoytheory,Overview.md"
  - "orcaflex/source-summaries/6Dbuoytheory,Sparbuoyandtowedfishaddedmassanddamping.md"
  - "orcaflex/source-summaries/6Dbuoytheory,Sparbuoyandtowedfishdrag.md"
  - "orcaflex/source-summaries/6Dbuoys,Commondata.md"
related_entities:
  - "../entities/6DBuoy.md"
  - "../entities/Line.md"
  - "../entities/Vessel.md"
  - "../entities/Wing.md"
  - "../entities/Shape.md"
related_concepts:
  - "../concepts/6dbuoy-theory.md"
---
# Spar Buoy

## Overview

A Spar Buoy is a hydrodynamic 6D Buoy subtype in OrcaFlex, designed for modelling axisymmetric surface-piercing bodies where the symmetry axis is normally vertical. It is one of two **stacked buoy** types (along with the Towed Fish), so named because its geometry is defined as a stack of coaxial cylinders placed end-to-end. The spar buoy cylinder stack is aligned with the buoy local $z$-axis.

Unlike the abstract Lumped Buoy, a Spar Buoy captures detailed surface-piercing effects -- heave stiffness, pitch/roll righting moments, and per-cylinder slam forces -- by calculating the intersection of each individual cylinder with the instantaneous water surface. Hydrodynamic loads follow Morison's equation and are calculated per-cylinder, with added mass and drag scaled according to each cylinder's proportion wet. This makes the Spar Buoy the most physically accurate of the three 6D Buoy subtypes for surface-piercing applications.

Despite its name, a Spar Buoy can model any axisymmetric rigid body, not just spar platforms. Spherical and conical shapes can be approximated by stacking short cylinders of gradually increasing or diminishing diameter. The Spar Buoy is also the only 6D Buoy subtype that supports wave load RAOs and added mass/damping matrices, giving it limited diffraction analysis capability.

## Purpose and Typical Use

Spar Buoys are used when accurate modelling of surface-piercing hydrodynamics matters:

- **CALM buoys** (Catenary Anchor Leg Mooring) -- large discus-shaped buoys that serve as mooring points for tankers
- **SPAR platforms** -- deep-draught floating production platforms with cylindrical hulls
- **Discus buoys** -- meteorological and oceanographic data collection platforms
- **Any axisymmetric surface-piercing body** where heave stiffness and righting moments in pitch and roll must be correctly captured

They are the tool of choice whenever the lumped buoy's simplistic surface-piercing model (a vertical stick with linearly-varying buoyancy) is inadequate. For bodies whose principal axis is horizontal rather than vertical, the Towed Fish subtype should be used instead.

## Key Properties

### Geometry

The spar buoy shape is built from a series of coaxial cylinders mounted end-to-end along the buoy local $z$-axis (the **stack**). Cylinders are numbered backwards along the axis -- cylinder 1 is at the base (lowest $z$), so that tables on the data form have the same ordering as a vertically-oriented buoy with the base at the bottom.

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Stack base centre (x, y, z) | length | Centre of the base of the stack, relative to buoy axes | Yes | -- |
| Number of cylinders | integer | Number of cylinders in the stack | Yes | -- |
| Outer diameter (per cylinder) | length | Outer diameter of each cylinder | Yes | -- |
| Inner diameter (per cylinder) | length | Inner diameter; > 0 makes cylinder hollow (free-flooding) | Yes | 0 |
| Length (per cylinder) | length | Length of each cylinder along the stack axis | Yes | -- |

**Hollow cylinders**: When inner diameter > 0, the cylinder is treated as free-flooding with sea water up to the instantaneous sea surface level. The contained water adds inertia in directions normal to the cylinder axis but NOT in the axial direction -- the water is treated as free to flow axially relative to the buoy. This distinction applies only when added mass and damping are specified by **values for each cylinder**; under the RAOs and matrices approach, the user is assumed to have already accounted for contained water in their matrices.

**Guidance**: Use more short cylinders even where the diameter is constant. More cylinders give more accurate results at the cost of computation speed. A spherical shape can be approximated by a series of short cylinders with diameters that increase to a maximum and then decrease again.

### Added Mass and Damping

The added mass and damping specification method determines how first-order hydrodynamic loads are calculated:

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Added mass and damping data | enum | **Values for each cylinder** or **RAOs and matrices for buoy** | Yes | Values for each cylinder |

#### Values for Each Cylinder Mode

Per-cylinder coefficients are supplied for the normal direction (perpendicular to the cylinder axis) and the axial direction (parallel to the cylinder axis). For a spar buoy, the normal direction is the $x$ and $y$ directions, and the axial direction is the $z$ direction.

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Normal added mass coefficient, Ca | dimensionless or variable | Added mass coefficient for flow normal to cylinder axis; can be constant or variable with normalised submergence | Yes | -- |
| Axial added mass coefficient, Ca | dimensionless | Added mass coefficient for flow parallel to cylinder axis (constant only) | Yes | -- |
| Normal added inertia coefficient, Cm | dimensionless | Fluid inertia coefficient normal to axis; ~ = 1+Ca | No | ~ |
| Axial added inertia coefficient, Cm | dimensionless | Fluid inertia coefficient parallel to axis; ~ = 1+Ca | No | ~ |
| Normal added moment of inertia | mass.length^2 | Added moment of inertia for rotation normal to cylinder axis | No | 0 |
| Axial added moment of inertia | mass.length^2 | Added moment of inertia for rotation about cylinder axis | No | 0 |
| Normal unit damping force | force/(length/s) | Damping force per unit velocity normal to cylinder axis | No | 0 |
| Axial unit damping force | force/(length/s) | Damping force per unit velocity parallel to cylinder axis | No | 0 |
| Normal unit damping moment | moment/(rad/s) | Damping moment per unit angular velocity normal to axis | No | 0 |
| Axial unit damping moment | moment/(rad/s) | Damping moment per unit angular velocity about axis | No | 0 |

The translational added mass force per cylinder follows the inertia component of Morison's equation:

$$f_A = Cm \Delta\, a_f - Ca \Delta\, a_c$$

where $\Delta$ is the reference fluid mass displaced instantaneously by the cylinder, $a_f$ is the fluid acceleration, and $a_c$ is the cylinder acceleration relative to earth. The $Cm$ value of `~` represents the standard $(1+Ca)$ form, where the 1 represents the Froude-Krylov force.

Rotational effects are simpler: since the sea is treated as irrotational, there is no rotational analogue of the $Cm\Delta a_f$ term, only an added moment of inertia proportional to the cylinder's angular acceleration, scaled by the proportion wet $\PW$.

**Reference fluid mass for hollow cylinders**: For the normal direction, the reference mass $\Dn$ always includes fluid trapped inside the cylinder (treated as if solid). For the axial direction, if the cylinder is hollow, the axial reference mass $\Da$ includes only the annulus mass, excluding the trapped fluid.

**Variable added mass**: The normal added mass coefficient $\Ca$ can optionally be defined as tabular variable data against normalised submergence $\hovers = h/s$, generalised from DNV RP-H103 section 3.2.13. When variable, the reference mass becomes a constant fully-submerged value $\Mn$, and all the variation with depth comes from the coefficient data. The smallest $\hovers$ must be -1 (cylinder about to enter water) with $\Ca = 0$. Data is truncated at both ends of the range. Added mass is frequency-dependent, so use data corresponding to your model's response frequency -- the high-frequency limit data from DNV RP-H103 may be inappropriate.

#### RAOs and Matrices Mode (Spar Buoy Only)

This mode applies wave loads, added mass, and damping for the whole buoy using user-supplied 6-DOF matrices at a specified origin. It is not available for Towed Fish or Lumped Buoys.

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| RAO, added mass and damping origin (x, y, z) | length | Point where RAO loads and matrices are applied | Yes | -- |
| Wave force RAOs (surge, heave, pitch) | varies | RAO amplitude and phase per wave frequency and direction | No | -- |
| Wave moment RAOs | varies | Moment RAOs per wave frequency and direction | No | -- |
| Added mass matrix | 6x6 matrix | Full added mass matrix at the RAO origin | No | 0 |
| Damping matrix | 6x6 matrix | Full linear damping matrix at the RAO origin | No | 0 |

In this mode, buoyancy is calculated using the **mean water level** rather than the instantaneous wave surface, because wave-related buoyancy effects are assumed to be accounted for in the RAOs. Drag is also calculated using the mean water level, despite the fact that nonlinear drag cannot be fully represented by linear RAOs.

### Drag, Slam, and Munk Moment (per cylinder)

Second-order drag follows the cross-flow principle applied per-cylinder. Drag forces and moments are separated into normal (perpendicular to cylinder axis) and axial (parallel to cylinder axis) components, with each part scaled by the cylinder's instantaneous proportion wet (or proportion dry for aerodynamic drag).

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Normal drag area | area | Drag area for flow normal to cylinder axis; typically $d \times l$ | Yes | -- |
| Axial drag area | area | Drag area for flow parallel to cylinder axis; typically $\pi d^2 / 4$ | Yes | -- |
| Normal drag area moment | length^5 | Rectified third moment of drag area about normal axis through cylinder centre | No | 0 |
| Axial drag area moment | length^5 | Rectified third moment of drag area about cylinder axis | No | 0 |
| Normal drag force coefficient | dimensionless | Drag force coefficient for normal direction | Yes | -- |
| Axial drag force coefficient | dimensionless | Drag force coefficient for axial direction | Yes | -- |
| Normal drag moment coefficient | dimensionless | Drag moment coefficient for normal direction | No | 0 |
| Axial drag moment coefficient | dimensionless | Drag moment coefficient for axial direction | No | 0 |
| Munk moment coefficient | dimensionless | Coefficient for destabilising Munk moment | No | 0 |
| Water entry slam coefficient | dimensionless or variable | Slam coefficient for water entry | No | 0 |
| Water exit slam coefficient | dimensionless or variable | Slam coefficient for water exit | No | 0 |

**Drag area moments** are the rectified third moments of drag area about the axis of rotation ($\Sigma A|r|^3$), with dimensions $L^5$. The modulus $|r|^3$ arises from the drag term in Morison's equation. For a cylinder of length $l$ and diameter $d$, the normal drag area moment is approximately $dl^4/32$ (using the projected rectangular area of the curved surface).

**Munk moment**: A destabilising moment that acts on slender bodies in near-axial flow, derived from potential flow theory. Applied as:

$$m_M = C_{MM}\, m\, \tfrac12 \sin(2\alpha)\, |\vec{v}|^2$$

where $m$ is the instantaneously displaced water mass, $\vec{v}$ is the flow velocity relative to the buoy at the stack midpoint, and $\alpha$ is the angle between the relative flow and the buoy axis. The moment is applied normal to the plane of the buoy axis and flow vector, acting to increase $\alpha$. For bluff bodies, flow separation reduces the Munk moment below the potential flow prediction, so a non-zero coefficient is only appropriate for slender, fully-submerged bodies in near-axial flow.

## Relationships

- **[[6DBuoy.md]]** -- Parent entity. Spar Buoy inherits all 6D Buoy common data (mass, inertia, connection type, initial position/attitude, Wings, Supports, Morison Elements, Applied Loads, contact modelling).
- **[[TowedFish.md]]** -- The other stacked buoy subtype. Identical theory but with the cylinder stack along the buoy $x$-axis instead of the $z$-axis.
- **[[LumpedBuoy.md]]** -- The simplest 6D Buoy subtype with abstract geometry and a less accurate surface-piercing model.
- **[[Vessel.md]]** -- The alternative for diffraction-dominated problems. Spar Buoys have limited diffraction capability via the RAOs and matrices mode, but Vessels remain the primary tool for wave-frequency RAO-driven motion.
- **[[Line.md]]** -- Lines can connect to Spar Buoys at offset positions, enabling study of line clashing effects.

## Gotchas and Notes

### Surface-Piercing Accuracy is Per-Cylinder

Spar buoys correctly model surface-piercing per-cylinder based on the actual intersection of each cylinder with the instantaneous water surface, accounting for cylinder orientation in the wave. This is dramatically more accurate than the lumped buoy model and is the primary reason to choose a spar buoy.

### Cylinder Numbering is Backwards

Cylinder 1 is at the base (lowest $z$) and appears at the bottom of the data form table. This seems counter-intuitive at first but ensures that a vertically-oriented spar buoy has its base cylinders at the bottom of the table.

### RAOs and Matrices Mode Limitations

Buoyancy and drag are both calculated using the mean water level, not the instantaneous wave surface. Nonlinear drag cannot be fully accounted for by linear RAOs. Added mass effects are always calculated using acceleration relative to earth, even if current acceleration is non-zero. This mode is only available for spar buoys (not towed fish or lumped buoys).

### Variable Added Mass is Frequency-Dependent

The added mass coefficient varies with oscillation frequency. Data from DNV RP-H103 Figure 3.2.13 represents the high-frequency limit and may be inappropriate for your model. Use data at the response frequency relevant to your analysis.

### Hollow Cylinder Reference Mass Asymmetry

For normal added mass, the reference mass includes trapped fluid (cylinder treated as solid). For axial added mass, only the annulus mass counts. This asymmetry reflects the assumption that trapped fluid is free to move axially but not normal to the axis.

### Munk Moment is for Fully-Submerged Bodies Only

The Munk moment coefficient is only well-defined for fully-submerged bodies. For surface-piercing buoys, set this to zero.

### Slam Force Continuity

Spar buoys do not need the artificial slam force ramping that lumped buoys require, because the waterplane area naturally varies continuously as each cylinder enters or exits the water. For hollow cylinders, a heuristic waterplane area $A_w = A_o - |\cos\theta| A_i$ varies smoothly between the annulus area (end-on entry) and the full cylinder area (side-on entry).

## See Also

- [[6DBuoy.md]] -- Parent 6D Buoy entity with all common properties, Wings, Supports, and results
- [[TowedFish.md]] -- Horizontally-oriented stacked buoy for towed equipment
- [[LumpedBuoy.md]] -- Simplest 6D Buoy with abstract geometry
- [[Vessel.md]] -- Alternative for diffraction-dominated problems
- [[Line.md]] -- Lines that connect to spar buoys
- [[../concepts/6dbuoy-theory.md]] -- Full theory of 6D Buoy hydrodynamics
