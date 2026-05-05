---
title: "Lumped Buoy"
product: "OrcaFlex"
type: entity
category: "object"
topics: ["lumped-buoy", "6d-buoy", "abstract-geometry", "simple-buoy", "proportion-wet", "added-mass", "damping", "drag", "fluid-inertia", "full-matrix", "diagonal-values", "slam-force", "morisons-equation"]
source_pages:
  - "orcaflex/source-summaries/6Dbuoys.md"
  - "orcaflex/source-summaries/6Dbuoys,Lumpedbuoyproperties.md"
  - "orcaflex/source-summaries/6Dbuoytheory,Overview.md"
  - "orcaflex/source-summaries/6Dbuoytheory,Lumpedbuoyaddedmass,dampinganddrag.md"
  - "orcaflex/source-summaries/6Dbuoys,Commondata.md"
related_entities:
  - "../entities/6DBuoy.md"
  - "../entities/SparBuoy.md"
  - "../entities/TowedFish.md"
  - "../entities/Line.md"
  - "../entities/Shape.md"
related_concepts:
  - "../concepts/6dbuoy-theory.md"
---
# Lumped Buoy

## Overview

A Lumped Buoy is the simplest 6D Buoy subtype in OrcaFlex. It models a rigid body with all six degrees of freedom but uses an **abstract geometry** -- defined solely by its total volume, centre of volume, and height -- rather than a detailed cylinder stack. Because its exact shape is not specified, OrcaFlex has limited information with which to model hydrodynamics and surface-piercing accurately.

The lumped buoy's surface-piercing model treats the body, for buoyancy purposes, as a cylinder of the given volume and height whose axis is always normal to the instantaneous water surface tangent plane. This means proportion wet, buoyancy force, and centre of wetted volume all vary **linearly** with vertical position, regardless of the buoy's orientation. The model provides **no contribution to roll and pitch stiffness** from free surface effects, so static stability of a floating lumped buoy is not correctly represented.

Despite these limitations, the lumped buoy is often the right choice when the exact geometry is unknown or when detailed hydrodynamics are not critical. Its fluid inertia can be specified using either simple diagonal coefficients (added mass, Ca, Cm per axis) or full $6{\times}6$ symmetric matrices, giving flexibility from quick estimates to detailed hydrodynamic data.

## Purpose and Typical Use

Lumped Buoys are used when geometric simplicity is acceptable:

- **Mid-water arch floats** -- buoyancy modules on risers and umbilicals where the exact shape does not dominate behaviour
- **Subsea manifolds and structures** -- pipelines end manifolds (PLEMs), pipeline end terminations (PLETs), and other subsea hardware where mass and drag area are the primary concerns
- **ROVs** -- remotely operated vehicles represented as a simple rigid body with mass, inertia, drag, and thrust (via applied loads)
- **Simple surface floats** -- marker buoys and small floats where an approximate treatment of surface-piercing is sufficient
- **Abstract bodies** -- any object where you know only its volume, mass, centre of mass, and drag characteristics, without detailed cross-sectional geometry
- **Purely kinematic uses** -- the "give buoy negligible properties" button zeroes all lumped buoy properties, creating a massless kinematic marker useful for coordinate frames or connection points

For accurate surface-piercing modelling, use a Spar Buoy or Towed Fish instead. For diffraction-dominated problems, use a Vessel.

## Key Properties

### Geometry

The lumped buoy geometry is the minimal set of parameters needed to define a body for buoyancy and hydrodynamics:

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Volume | length^3 | Total volume of the buoy | Yes | -- |
| Centre of volume (x, y, z) | length | Position relative to buoy axes | Yes | -- |
| Height | length | Vertical extent; assumed equally spaced about centre of volume | Yes | -- |

**Height** is used for two main purposes: (1) determining the contact area for seabed and elastic solid contact, and (2) calculating the proportion wet $\PW$ for scaling hydrostatic and hydrodynamic forces. Height is taken to be **independent of buoy rotation**.

### Damping

Linear hydrodynamic damping forces and moments are proportional to the buoy's velocity or angular velocity, scaled by the proportion wet $\PW$.

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Unit damping forces (x, y, z) | force/(length/s) | Damping force per unit velocity in each buoy axis direction | No | 0 |
| Unit damping moments (x, y, z) | moment/(rad/s) | Damping moment per unit angular velocity about each buoy axis | No | 0 |

The damping force in each direction is $f_D = -\PW \cdot UDF \cdot v$, where $UDF$ is the unit damping force and $v$ is the buoy velocity component (either relative to earth or relative to fluid, as specified in the common data). Damping moments follow the same pattern with angular velocity. Linear damping is primarily used to represent wave radiation damping for surface-piercing buoys, with data typically obtained from a 3D diffraction model or empirical tests such as roll decay measurements.

### Drag

Hydrodynamic and aerodynamic drag forces follow the quadratic drag term from Morison's equation. The same formulation applies to both fluids, with the proportion wet $\PW$ used for hydrodynamics and proportion dry ($1-\PW$) used for aerodynamics.

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Drag areas (x, y, z) | area | Area exposed to drag in each buoy axis direction | No | 0 |
| Drag coefficients translational (x, y, z) | dimensionless | Drag coefficient for each direction | No | 0 |
| Drag area moments (x, y, z) | length^5 | Third absolute moment of drag area about each axis | No | 0 |
| Drag moment coefficients rotational (x, y, z) | dimensionless | Drag moment coefficient for each axis | No | 0 |

The drag force in each direction is $f_R = -\tfrac12 p \rho C_D A v |\vec{v}|$, where $p$ is the proportion wet or dry, $\rho$ is the fluid density, and $\vec{v}$ is the buoy velocity relative to the fluid. Drag moments use drag area moments (third absolute moments about the axis) instead of drag areas.

**Aerodynamic drag** is only included if the "include wind loads on 6D buoys" option is enabled in the environment data.

### Fluid Inertia (Added Mass)

The fluid inertia properties -- added mass and fluid acceleration loads -- can be specified in two ways:

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Fluid inertia specification | enum | **Diagonal values** or **Full matrices** | Yes | Diagonal values |

#### Diagonal Values Mode

Each buoy axis direction is specified independently, with no cross-coupling between directions.

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Hydrodynamic mass (x, y, z) | mass | Reference hydrodynamic mass for each direction; ~ = displaced mass (= volume x water density) | No | ~ |
| Ca translational (x, y, z) | dimensionless | Added mass coefficient for each direction | No | 0 |
| Cm translational (x, y, z) | dimensionless | Added inertia coefficient for each direction; ~ = 1+Ca | No | ~ |
| Hydrodynamic inertia (x, y, z) | mass.length^2 | Reference hydrodynamic inertia for each rotational direction | No | 0 |
| Ca rotational (x, y, z) | dimensionless | Rotational added mass coefficient for each direction | No | 0 |

The translational added mass force per direction follows Morison's equation:

$$f_A = Cm \cdot \PW \cdot M_{ref} \cdot a_f - Ca \cdot \PW \cdot M_{ref} \cdot a_b$$

where $M_{ref}$ is the reference hydrodynamic mass, $a_f$ is the fluid acceleration, and $a_b$ is the buoy acceleration. The Cm value `~` expands to $1+Ca$, where the 1 represents the Froude-Krylov force.

Rotational added mass is simpler -- since the fluid is treated as irrotational, there is no rotational analogue of the $Cm$ term, only an added moment of inertia: $m_A = -Ca^r \cdot \PW \cdot I_{ref} \cdot \omega_b'$, where $I_{ref}$ is the reference hydrodynamic inertia and $\omega_b'$ is the buoy angular acceleration.

#### Full Matrices Mode

When full coupling between all six degrees of freedom is needed, $6{\times}6$ symmetric matrices are supplied at the centre of volume for the fully-submerged geometry. Both matrices are scaled by the instantaneous proportion wet $\PW$:

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Added mass matrix | 6x6 matrix | Full added mass matrix, simply added to the buoy's virtual mass matrix | No | 0 |
| Fluid inertia matrix | 6x6 matrix | Full fluid inertia matrix, multiplied by the fluid acceleration vector to produce fluid acceleration loads | No | 0 |

The $3{\times}3$ blocks of both matrices have mixed units:
$$\left[\begin{matrix} M & ML \\ ML & ML^2 \end{matrix}\right]$$
where $M$ and $L$ denote the units of mass and length. The matrices are applied at the centre of wetted volume.

### Slam and Water Exit Forces

Slam forces as the buoy enters or exits the water surface can be modelled separately for entry and exit:

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Slam data -- water entry | enum or variable | None, Constant coefficient, or Variable with submergence | No | None |
| Slam data -- water exit | enum or variable | None, Constant coefficient, or Variable with submergence | No | None |
| Slam area | area | Waterplane area for constant slam coefficient; 0 disables slam entirely for that direction | No | 0 |

For constant coefficient slam, the slam area is **ramped up over the first 10%** of passage through the surface and **ramped down over the last 10%**, to avoid force discontinuities that would prevent a dynamic equilibrium position. The total slam impulse is correct even though instantaneous forces are approximate.

For variable slam data, a circular cylindrical geometry is imputed to the buoy, with the half-span being constant and equal to half the user-specified height. Variable data removes the need for artificial ramping.

## Relationships

- **[[6DBuoy.md]]** -- Parent entity. Lumped Buoy inherits all 6D Buoy common data (mass, inertia, connection type, initial position/attitude, Wings, Supports, Morison Elements, Applied Loads, contact modelling, and all result categories).
- **[[SparBuoy.md]]** -- The accurate surface-piercing alternative. When lumped buoy surface-piercing inaccuracy is unacceptable, use a Spar Buoy with cylinders approximating the actual shape.
- **[[TowedFish.md]]** -- The horizontally-oriented stacked buoy alternative.
- **[[Vessel.md]]** -- If the body is large enough that diffraction effects dominate over drag/inertia, a Vessel may be more appropriate.
- **[[Shape.md]]** -- Elastic solids that the lumped buoy can contact, using its height to determine contact area.

## Gotchas and Notes

### Surface-Piercing Model is Unrealistic

This is the single most important caveat for lumped buoys. The surface-piercing model treats the buoy as a cylinder of the given volume and height whose axis is always normal to the water surface tangent plane. Proportion wet $\PW$, buoyancy force, and centre of wetted volume all vary **linearly** with vertical position, regardless of orientation. There is **no roll or pitch stiffness** from free surface effects.

The consequences are:
- When the centre of volume is $\frac{h}{2}$ or more above the surface: $\PW = 0$, buoyancy is zero
- When the centre of volume is on the surface: $\PW = \frac12$, buoyancy is half the Archimedean value, applied $\frac{h}{4}$ below the surface
- When the centre of volume is $\frac{h}{2}$ or more below the surface: $\PW = 1$, full Archimedean buoyancy at the centre of volume

For any application where surface-piercing stability matters, use a Spar Buoy or Towed Fish instead.

### Hydrodynamic Moments Caution

Hydrodynamic moments are calculated based on the buoy's angular velocity and acceleration only, with no fluid angular velocity contribution (the fluid is treated as irrotational). If you are uncertain about the correctness of the model, set the moment terms (drag area moments, drag moment coefficients, Ca rotational) to zero. On a lumped buoy, moments will then be omitted entirely from hydrodynamics. For Spar Buoys, moments arise naturally from the distribution of forces along the cylinder axis, so this concern does not apply.

### Slam Force Ramping (Constant Coefficient)

With constant slam coefficients, the slam area is artificially ramped up over the first 10% of passage through the surface and ramped down over the last 10%. This avoids discontinuities that would otherwise prevent the dynamic solver from finding an equilibrium. The total slam impulse is correct, but instantaneous forces near the surface are approximate. Variable slam data avoids this by providing a naturally-varying slam coefficient.

### Contact Force Dependence on Height

The lumped buoy height determines the contact area used for seabed and shape contact calculations. If height is set unrealistically small or large, contact forces will be correspondingly scaled. Set the total contact area explicitly if you need to override this.

### Diagonal vs Full Matrices

The diagonal values mode assumes no cross-coupling between translational directions or between translation and rotation. If your hydrodynamic data includes significant off-diagonal terms (e.g. surge-heave coupling, heave-pitch coupling), use the full matrices mode. The matrices are defined at the centre of volume for the fully-submerged geometry and are scaled by proportion wet.

### Fluid Inertia Reference Mass

When hydrodynamic mass is set to `~`, it defaults to the displaced mass (volume x water density). This is usually the correct choice. Only override it when the appropriate reference mass differs significantly from simple displacement.

## See Also

- [[6DBuoy.md]] -- Parent 6D Buoy entity with all common properties, Wings, Supports, and results
- [[SparBuoy.md]] -- Accurate surface-piercing alternative with per-cylinder cylinder stack geometry
- [[TowedFish.md]] -- Horizontally-oriented stacked buoy alternative
- [[Vessel.md]] -- Alternative for diffraction-dominated problems
- [[Shape.md]] -- Elastic solids for contact modelling with lumped buoys
- [[../concepts/6dbuoy-theory.md]] -- Full theory of 6D Buoy hydrodynamics including lumped buoy specific calculations
