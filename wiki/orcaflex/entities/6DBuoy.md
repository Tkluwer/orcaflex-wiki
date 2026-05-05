---
title: "6D Buoy"
product: "OrcaFlex"
type: entity
category: "object"
topics: ["6d-buoy", "rigid-body", "lumped-buoy", "spar-buoy", "towed-fish", "hydrodynamics", "morisons-equation", "surface-piercing", "wings", "contact-forces", "slam-force", "drag", "added-mass", "damping"]
source_pages:
  - "orcaflex/source-summaries/6Dbuoys.md"
  - "orcaflex/source-summaries/6Dbuoys,Commondata.md"
  - "orcaflex/source-summaries/6Dbuoys,Appliedloads.md"
  - "orcaflex/source-summaries/6Dbuoys,Results.md"
  - "orcaflex/source-summaries/6Dbuoytheory,Overview.md"
  - "orcaflex/source-summaries/6Dbuoys,Lumpedbuoyproperties.md"
  - "orcaflex/source-summaries/6Dbuoys,Sparbuoyandtowedfishproperties.md"
  - "orcaflex/source-summaries/6Dbuoys,Wings.md"
  - "orcaflex/source-summaries/6Dbuoys,Wingdata.md"
  - "orcaflex/source-summaries/6Dbuoys,Morisonelements.md"
  - "orcaflex/source-summaries/6Dbuoys,Supports.md"
  - "orcaflex/source-summaries/6Dbuoys,Otheruses.md"
  - "orcaflex/source-summaries/6Dbuoytheory,Sparbuoyandtowedfishaddedmassanddamping.md"
  - "orcaflex/source-summaries/Wingtypedata.md"
  - "orcaflex/source-summaries/6Dbuoytheory,Contactforces.md"
  - "orcaflex/source-summaries/6Dbuoytheory,Slamforce.md"
  - "orcaflex/source-summaries/6Dbuoys,Modellingasurface-piercingbuoy.md"
  - "orcaflex/source-summaries/6Dbuoys,Hydrodynamicpropertiesofarectangularbox.md"
  - "orcaflex/source-summaries/6Dbuoytheory,Lumpedbuoyaddedmass,dampinganddrag.md"
  - "orcaflex/source-summaries/6Dbuoytheory,Sparbuoyandtowedfishdrag.md"
related_entities:
  - "../entities/Line.md"
  - "../entities/Vessel.md"
  - "../entities/Turbine.md"
  - "../entities/Wing.md"
  - "../entities/Support.md"
  - "../entities/Shape.md"
  - "../entities/MorisonElement.md"
related_concepts:
  - "../concepts/6dbuoy-theory.md"
---
# 6D Buoy

## Overview

A 6D Buoy is a general-purpose rigid body in OrcaFlex that possesses all six degrees of freedom -- three translational ($X, Y, Z$) and three rotational (Rotation 1, 2, 3). It is intended for use in the drag/inertia regime where Morison's equation applies, meaning its diameter must be much smaller than the wavelength it experiences. If this condition is not met, diffraction effects tend to dominate and a Vessel object may be more suitable.

Three subtypes are available, each with increasing geometric fidelity:

| Subtype | Geometry | Axis | Primary Use |
|---------|----------|------|-------------|
| **Lumped Buoy** | Abstract -- only volume, centre of volume, and height defined | Vertical (assumed) | Simple floats, mid-water arches, pipeline manifolds, ROVs |
| **Spar Buoy** | Stack of coaxial cylinders along buoy $z$-axis | Vertical (normal) | CALM buoys, SPAR platforms, discus buoys, any axisymmetric surface-piercing body |
| **Towed Fish** | Stack of coaxial cylinders along buoy $x$-axis | Horizontal (normal) | Towed streamer equipment, horizontally-oriented bodies |

All subtypes can have Wings attached (rectangular lift surfaces), Morison Elements rigidly fixed (additional hydrodynamic cylinders), and Supports attached (cylinders that guide and contact lines). 6D Buoys can be free, fixed, anchored, or connected to a parent object. They model weight, buoyancy, added mass, damping, drag, slam, wing loads, applied loads, and contact forces with the seabed and elastic solids.

## Purpose & Typical Use

6D Buoys model objects that are **not vessels** -- they do not have RAOs for wave-frequency motion by default and are fundamentally drag/inertia-regime objects. Common applications:

- **Lumped Buoy**: Quick modelling of a subsea manifold, mid-water arch buoyancy module, simple surface float, or an ROV. Used when detailed hydrodynamics are not critical and an approximate treatment of surface-piercing is acceptable.
- **Spar Buoy**: Modelling axisymmetric surface-piercing buoys such as CALM buoys, SPAR platforms, and meteorological discus buoys. Suitable when surface-piercing effects (heave stiffness, pitch/roll righting moments) must be accurately captured. Despite the name, can model any axisymmetric body.
- **Towed Fish**: Modelling horizontally-oriented towed bodies such as streamer depth controllers and towed instrument packages. Identical to spar buoy but with the cylinder stack along $x$.
- **Historical uses**: 6D buoys were historically used as a workaround to connect line ends for moment transfer, or as convenient frames of reference. These tasks are now better handled by Constraint objects, which were developed specifically for these applications.

## Key Properties

### Common Data (all subtypes)

These data items apply to all three buoy types.

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Name | string | Identifier for the buoy | Yes | -- |
| Type | enum | Lumped buoy, Spar buoy, or Towed fish | Yes | -- |
| Wave calculation method | enum | Method for computing wave kinematics at the buoy | No | Specified by environment |
| Disturbance vessel | enum | Whether the buoy experiences sea state disturbance from a vessel | No | None |
| Connection | enum | Free, Fixed, Anchored, or Connected to another object | Yes | Free |
| Initial position (x, y, z) | length | Connection coordinates determining initial buoy origin position | Yes | -- |
| Initial attitude (Rotation 1, 2, 3) | angle | Successive rotations defining buoy axes orientation | Yes | 0, 0, 0 |
| Degrees of freedom in static analysis | enum | None, X,Y,Z, or All | Yes | All |
| Mass | mass | Mass of the buoy | Yes | -- |
| Mass moments of inertia (about Bx, By, Bz) | mass.length^2 | Solid moments of inertia about centre of mass through buoy axes | Yes | -- |
| Damping relative to | enum | Earth or Fluid (controls reference frame for damping velocities) | Yes | Earth |
| Centre of mass (x, y, z) | length | Position relative to buoy origin | Yes | -- |
| Bulk modulus | pressure | Compressibility of the buoy; use infinity for incompressible | Yes | infinity |
| Characteristic length | length | Characteristic scale for solver convergence (on all objects data form) | No | ~ (automatic) |
| Characteristic force | force | Characteristic scale for solver convergence (on all objects data form) | No | ~ (automatic) |
| Total contact area | area | Used for contact force calculation; ~ gives default from geometry; 0 disables contact | No | ~ |
| Seabed friction coefficient | dimensionless | Coulomb friction coefficient for seabed contact ($\mu$ in $f \leq \mu R$) | No | 0 |

**Connection types**:
- **Free**: Buoy position and orientation determined by static and dynamic analysis
- **Fixed**: Buoy position and orientation held constant
- **Anchored**: Buoy position fixed, orientation free
- **Connected**: Buoy attached to a parent object (Vessel, Line, etc.)

**Initial attitude**: Three successive rotations define the orientation of buoy axes $\Bxyz$:
1. Align buoy axes with connection axes
2. Apply Rotation 1 about $B\urm{x}$
3. Apply Rotation 2 about the new $B\urm{y}$ direction
4. Apply Rotation 3 about the final $B\urm{z}$ direction

**Mass moments of inertia**: These are the diagonal terms in the structural inertia matrix about the centre of mass. The off-diagonal terms are taken to be zero, so buoy axes must be aligned with the principal directions of structural inertia.

### Lumped Buoy Properties

Lumped buoys have an abstract geometry defined by volume, centre of volume, and height.

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Volume | length^3 | Total volume of the buoy | Yes | -- |
| Centre of volume (x, y, z) | length | Position relative to buoy axes | Yes | -- |
| Height | length | Vertical extent; equally spaced about centre of volume | Yes | -- |
| Unit damping forces (x, y, z) | force/(length/s) | Damping force per unit velocity in each direction | No | 0 |
| Unit damping moments (x, y, z) | moment/(rad/s) | Damping moment per unit angular velocity about each axis | No | 0 |
| Drag areas (x, y, z) | area | Area exposed to drag in each buoy axes direction | No | 0 |
| Drag coefficients (x, y, z) | dimensionless | Drag coefficient for each direction | No | 0 |
| Drag area moments (x, y, z) | length^5 | Third absolute moment of drag area about each axis | No | 0 |
| Drag moment coefficients (x, y, z) | dimensionless | Drag moment coefficient for each axis | No | 0 |
| Fluid inertia specification | enum | Diagonal values or Full matrices | Yes | Diagonal values |
| Hydrodynamic mass (x, y, z) | mass | Reference hydrodynamic mass per direction (diagonal mode); ~ = displaced mass (= volume x water density) | No | ~ |
| Ca translational (x, y, z) | dimensionless | Added mass coefficient per direction (diagonal mode) | No | 0 |
| Cm translational (x, y, z) | dimensionless | Added inertia coefficient per direction; ~ = 1+Ca (diagonal mode) | No | ~ |
| Hydrodynamic inertia (x, y, z) | mass.length^2 | Reference hydrodynamic inertia per direction (diagonal mode) | No | 0 |
| Ca rotational (x, y, z) | dimensionless | Rotational added mass coefficient per direction (diagonal mode) | No | 0 |
| Added mass matrix | 6x6 matrix | Full added mass matrix in mixed mass/length units (full matrices mode) | No | 0 |
| Fluid inertia matrix | 6x6 matrix | Full fluid inertia matrix in mixed mass/length units (full matrices mode) | No | 0 |
| Slam data -- water entry | enum/varies | Constant coefficient or variable with submergence | No | None |
| Slam data -- water exit | enum/varies | Constant coefficient or variable with submergence | No | None |
| Slam area | area | Waterplane area for constant slam coefficient; 0 disables slam | No | 0 |

**Fluid inertia matrix units**: For the full $6{\times}6$ matrices, the $3{\times}3$ blocks have units
$$
\left[
    \begin{matrix}
        M & ML \\
        ML & ML^2
    \end{matrix}
\right]
$$
where $M$ and $L$ denote the units of mass and length.

**Slam area ramping**: For lumped buoys with constant slam coefficients, the slam area is ramped up over the first 10% of passage through the surface and ramped down over the last 10%, to avoid force discontinuities that would preclude a dynamic equilibrium position.

### Spar Buoy & Towed Fish Properties

Spar buoys and towed fish (collectively called **stacked buoys**) are modelled as a stack of coaxial cylinders. The spar buoy's symmetry axis is the local $z$-axis; the towed fish's is the local $x$-axis.

**Cylinders are numbered backwards along their axis.** For a spar buoy, cylinder 1 is at the base (lowest $z$), and cylinders appear in order at the bottom of the data table. For a towed fish, cylinder 1 is at the most negative $x$ end.

#### Geometry

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Stack base centre (x, y, z) | length | Centre of the base of the stack, relative to buoy axes | Yes | -- |
| Number of cylinders | integer | Number of cylinders in the stack | Yes | -- |
| Outer diameter (per cylinder) | length | Outer diameter of each cylinder | Yes | -- |
| Inner diameter (per cylinder) | length | Inner diameter; > 0 means hollow (free-flooding) | Yes | 0 |
| Length (per cylinder) | length | Length of each cylinder along the stack axis | Yes | -- |

**Hollow cylinders**: If inner diameter > 0, the cylinder is treated as free-flooding with sea water. Trapped water adds inertia normal to the cylinder axis but NOT in the axial direction (water is free to flow axially).

#### Added Mass and Damping

The specification method determines how hydrodynamic loads are calculated:

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Added mass and damping data | enum | Values for each cylinder, or RAOs & matrices for buoy (spar buoy only) | Yes | Values for each cylinder |

**Values for each cylinder mode** -- per-cylinder data:

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Normal added mass coefficient, Ca | dimensionless | Added mass coefficient for flow normal to cylinder axis; can be constant or variable with normalised submergence | Yes | -- |
| Axial added mass coefficient, Ca | dimensionless | Added mass coefficient for flow parallel to cylinder axis (constant only) | Yes | -- |
| Normal added inertia coefficient, Cm | dimensionless | Fluid inertia coefficient normal to axis; ~ = 1+Ca | No | ~ |
| Axial added inertia coefficient, Cm | dimensionless | Fluid inertia coefficient parallel to axis; ~ = 1+Ca | No | ~ |
| Normal added moment of inertia | mass.length^2 | Added moment of inertia for rotation normal to cylinder axis | No | 0 |
| Axial added moment of inertia | mass.length^2 | Added moment of inertia for rotation about cylinder axis | No | 0 |
| Normal unit damping force | force/(length/s) | Damping force per unit velocity normal to cylinder axis | No | 0 |
| Axial unit damping force | force/(length/s) | Damping force per unit velocity parallel to cylinder axis | No | 0 |
| Normal unit damping moment | moment/(rad/s) | Damping moment per unit angular velocity normal to axis | No | 0 |
| Axial unit damping moment | moment/(rad/s) | Damping moment per unit angular velocity about axis | No | 0 |

**Variable added mass**: The normal added mass coefficient $\Ca$ can optionally be defined as a function of normalised submergence $\hovers = h/s$ (generalised from DNV RP-H103 *3.2.13*), using tabular variable data. When variable, must provide at least two values; smallest $\hovers$ must be -1 with $\Ca=0$.

**RAOs & matrices mode** (spar buoy only):

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| RAO, added mass and damping origin (x, y, z) | length | Point where RAO loads and matrices are applied, relative to buoy axes | Yes | -- |
| Wave force RAOs (surge, heave, pitch) | varies | RAO amplitude and phase per wave frequency/direction | No | -- |
| Wave moment RAOs | varies | Moment RAOs per wave frequency/direction | No | -- |
| Added mass matrix | 6x6 matrix | Full added mass matrix applied at the RAO origin | No | 0 |
| Damping matrix | 6x6 matrix | Full linear damping matrix applied at the RAO origin | No | 0 |

In RAOs & matrices mode, buoyancy is calculated using the mean water level rather than the instantaneous wave surface, and drag is also calculated using mean water level.

#### Drag and Slam (per cylinder)

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Normal drag area | area | Drag area for flow normal to cylinder axis | Yes | -- |
| Axial drag area | area | Drag area for flow parallel to cylinder axis | Yes | -- |
| Normal drag area moment | length^5 | Rectified third moment of drag area about normal axis through cylinder centre | No | 0 |
| Axial drag area moment | length^5 | Rectified third moment of drag area about cylinder axis | No | 0 |
| Normal drag force coefficient | dimensionless | Drag force coefficient for normal direction | Yes | -- |
| Axial drag force coefficient | dimensionless | Drag force coefficient for axial direction | Yes | -- |
| Normal drag moment coefficient | dimensionless | Drag moment coefficient for normal direction | No | 0 |
| Axial drag moment coefficient | dimensionless | Drag moment coefficient for axial direction | No | 0 |
| Munk moment coefficient | dimensionless | Coefficient for destabilising Munk moment on slender bodies | No | 0 |
| Water entry slam coefficient | dimensionless or varies | Constant or variable slam coefficient for water entry | No | 0 |
| Water exit slam coefficient | dimensionless or varies | Constant or variable slam coefficient for water exit | No | 0 |

**Drag areas for a cylinder** (as guidance):
- Normal drag area: $d \times l$ (diameter x length)
- Axial drag area: $\pi d^2 / 4$ (end disc area)

**Drag area moments** are the rectified third moments of drag area about the axis of rotation, with dimensions $L^5$. For a cylinder of length $l$ and diameter $d$, the normal area moment is approximately $dl^4 / 32$ (from the projected rectangular area).

**Munk moment**: A destabilising moment on slender bodies in near-axial flow, derived from potential flow theory. Only well-defined for fully-submerged bodies. Applied as:
$$m_\mathrm{M} = C_\mathrm{MM}\ m\ \tfrac12 \sin(2\alpha)\ \lvert \vec{v} \rvert^2$$
where $m$ is the displaced water mass, $\vec{v}$ is flow velocity relative to buoy, and $\alpha$ is the angle between flow and buoy axis.

### Wing Properties

6D buoys can have multiple Wings attached. Wings are rectangular lift surfaces that experience lift, drag, and moment due to relative fluid flow.

#### Wing Data (per wing)

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Name | string | Identifier for the wing | Yes | -- |
| Span | length | Wing length in $W\urm{z}$ direction (principal axis) | Yes | -- |
| Chord | length | Wing width in $W\urm{x}$ direction (towards leading edge) | Yes | -- |
| Centre of wing (x, y, z) | length | Wing origin position relative to buoy axes | Yes | -- |
| Azimuth | angle | First rotation angle (about $B\urm{z}$); can be constant, variable, or external function | Yes | -- |
| Declination | angle | Second rotation angle (about new $W\urm{y}$); can be constant, variable, or external function | Yes | -- |
| Gamma | angle | Third rotation angle (about final $W\urm{z}$) -- wing pitch; can be constant, variable, or external function | Yes | -- |
| Wing type | reference | Wing type defining lift/drag/moment coefficient tables | Yes | -- |

**Wing orientation sequence**:
1. Start with wing axes $\Wxyz$ aligned with buoy axes $\Bxyz$
2. Rotate about $B\urm{z}$ by azimuth
3. Rotate about new $W\urm{y}$ by declination -- sets $W\urm{z}$ direction
4. Rotate about final $W\urm{z}$ by gamma -- adjusts wing pitch

**Wing axes**: $W\urm{y}$ is normal to the wing (positive side = direction of positive lift), $W\urm{x}$ and $W\urm{z}$ are in the wing plane. $W\urm{x}$ is normally towards the leading edge. Increasing gamma moves the leading edge in the direction of positive lift.

#### Wing Type Data (shared across wings)

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Name | string | Identifier for the wing type | Yes | -- |
| Incidence angle ($\alpha$) | angle (table) | Angle between relative flow and wing surface; range -90 to +90 degrees | Yes | -- |
| Lift coefficient, $\C{l}(\alpha)$ | dimensionless (table) | Lift coefficient; must be zero at $\alpha = \pm 90\degree$ | Yes | -- |
| Drag coefficient, $\C{d}(\alpha)$ | dimensionless (table) | Drag coefficient; cannot be negative; must be zero at $\alpha = \pm 90\degree$ | Yes | -- |
| Moment coefficient, $\C{m}(\alpha)$ | dimensionless (table) | Moment coefficient; must be zero at $\alpha = \pm 90\degree$ | Yes | -- |
| UA enabled | boolean | Enable unsteady aerodynamics model (turbines only) | No | false |
| alpha0 | angle | Zero lift angle of attack (turbines only) | No | 0 |
| Cd0 | dimensionless | Drag coefficient at alpha0 (turbines only) | No | 0 |
| Cm0 | dimensionless | Moment coefficient at alpha0 (turbines only) | No | 0 |
| Cn1, Cn2 | dimensionless | Lagged normal force coefficients at leading edge separation (turbines only) | No | -- |
| Cn_alpha | per radian | Normal force coefficient gradient in linear region (turbines only) | No | 0 |
| Strouhal number | dimensionless | Strouhal shedding frequency (turbines only) | No | -- |
| Cutout | angle | UA cutout angle; blending starts within 5 degrees (turbines only) | No | -- |
| Filter cutoff | dimensionless | Cutoff reduced frequency for UA low-pass filtering (turbines only) | No | -- |
| Wing type pen | enum | Use buoy pen or wing pen for drawing | No | Use buoy pen |
| Shaded drawing file | filepath | Imported 3D model for shaded graphics | No | None |
| Draw size | length or ~ | Scale for imported model (~ = absolute coordinates) | No | 1 |
| Culling mode | boolean | Face culling for 3D model drawing | No | true |
| Mirror in plane | enum | Mirror 3D model about specified plane | No | None |

**Wing loads** (per wing):

Lift force: $f\urm{L} = \frac12 p\, \C{l}(\alpha) \rho\, a |\vec{v}|^2$

Drag force: $\vec{f}\urm{D} = \frac12 p\, \C{d}(\alpha) \rho\, a \vec{v}|\vec{v}|$

Moment: $m = \frac12 p\, \C{m}(\alpha) \rho\, a |\vec{v}|^2 c$

where $p$ = proportion wet or proportion dry, $\rho$ = fluid density, $a$ = wing area, $\vec{v}$ = relative flow velocity, $c$ = chord.

**Fluid determination**: If wing is fully submerged, sea density and velocity are used. If fully above surface and wind loads on wings are enabled, air density and velocity are used. If partially submerged, loads are scaled by proportion wet $\PW$ (sea) and proportion dry $1-\PW$ (air).

### Applied Loads

External loads can be applied to any 6D buoy.

#### Global Loads

Fixed relative to global axes -- do NOT rotate with the buoy.

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Global applied force (GX, GY, GZ) | force | Force components in global axes; constant, variable, or external function | No | 0 |
| Global applied moment (GX, GY, GZ) | moment | Moment components about global axes; constant, variable, or external function | No | 0 |
| Point of application (x, y, z) | length | Load application point relative to buoy origin in buoy axes | No | 0, 0, 0 |

#### Local Loads

Fixed relative to buoy axes -- DO rotate with the buoy. Suitable for modelling thrusters.

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Local applied force (x, y, z) | force | Force components in buoy axes; constant, variable, or external function | No | 0 |
| Local applied moment (x, y, z) | moment | Moment components about buoy axes; constant, variable, or external function | No | 0 |
| Point of application (x, y, z) | length | Load application point relative to buoy origin in buoy axes | No | 0, 0, 0 |

### Results

All results are organised into categories. Position and orientation, velocity, acceleration, and sea state results are reported at a user-specified point $\vec{p}$ on the buoy in local coordinates; setting $\vec{p}=(0,0,0)$ reports results at the buoy origin.

#### Position and Orientation

| Result | Description |
|--------|-------------|
| X, Y, Z | Global position of point $\vec{p}$ on the buoy |
| Dynamic x, y, z | Position of $\vec{p}$ relative to static state, in static axis directions |
| Rotation 1, 2, 3 | Orientation relative to global axes (Rotation 2: -90 to +90 deg) |
| Dynamic Rx, Ry, Rz | Orientation relative to static orientation (vector form) |
| Azimuth, Declination | Azimuth and declination of buoy local $z$-axis |

#### Velocity and Acceleration

| Result | Description |
|--------|-------------|
| Velocity, GX/GY/GZ Velocity | Velocity magnitude and global components at $\vec{p}$, relative to earth |
| x/y/z Velocity | Velocity components in buoy axes at $\vec{p}$, relative to earth |
| Acceleration, GX/GY/GZ Acceleration | Acceleration magnitude and global components at $\vec{p}$ |
| x/y/z Acceleration | Acceleration components in buoy axes at $\vec{p}$ |
| Angular Velocity (mag, x, y, z) | Angular velocity magnitude and buoy-axes components |
| Angular Acceleration (mag, x, y, z) | Angular acceleration magnitude and buoy-axes components |
| Acceleration rel. g (mag, x, y, z) | Acceleration at $\vec{p}$ relative to free-fall (accelerometer reading) |

#### Sea State

| Result | Description |
|--------|-------------|
| Dry Length | Length of buoy above water surface (calculated per-type) |
| Wetted Volume | Volume of buoy below water surface (calculated per-type) |
| Sea Surface Z | Global Z of sea surface above/below $\vec{p}$ |
| Sea Surface Clearance | Vertical clearance from $\vec{p}$ to sea surface (negative = submerged) |
| Sea Velocity (mag, X, Y, Z) | Water particle velocity at $\vec{p}$ |
| Sea Acceleration (mag, X, Y, Z) | Water particle acceleration at $\vec{p}$ |

#### Force and Moment

| Result | Description |
|--------|-------------|
| Connection Force/Moment (mag, x, y, z) | Total force/moment from parent object (includes structural and added inertia) |
| Applied Force/Moment (mag, Lx, Ly, Lz) | Sum of all local and global applied loads in buoy axes |
| Solid Contact Force (mag, Lx, Ly, Lz) | Force from contact with elastic solids in buoy axes |

#### Morison Element Results

Available if the buoy has Morison elements. Reported per element and summed.

#### Support Results

Available if the buoy has supports. Reported per support and summed. Includes: Support Reaction Force, Support Contact Clearance, Support Contact Arc Length, Support Lift Out, Support Off End Contact Distance, and Suppors Force/Moment (summed).

#### Slam Load Results

Available for lumped buoys with non-zero slam area and coefficient, and for spar buoys/towed fish with non-zero slam coefficient. Includes: Slam Force (mag and global components) and Slam Moment (global components).

#### Wing Results

Per wing: Wing position (X, Y, Z), Wing orientation (Azimuth, Declination, Gamma), Lift/Drag/Moment forces, Incidence Angle, and Beta Angle. All fluid-related wing results are reported for the **principal fluid** -- air if proportion dry > 0.5 and wind loads on wings are enabled, otherwise sea.

## Relationships

6D Buoys connect to and interact with other OrcaFlex entities:

- **Line** -- Lines can be connected to a 6D buoy (at an offset position from the buoy origin), allowing study of line clashing. Connection loads including structural and added inertia are reported.
- **Vessel** -- The alternative to a 6D buoy when diffraction effects dominate (diameter not << wavelength). Spar buoys have limited diffraction capability via RAOs & matrices. A 6D buoy can be connected to a vessel and used for sea fastening calculations.
- **Wing** -- Rectangular lift surfaces attached to a 6D buoy at specified positions and orientations. Wings experience lift, drag, and moment from relative fluid flow. Each wing references a Wing Type for its coefficient tables.
- **Support** -- Sets of cylinders rigidly fixed to a 6D buoy that contact and guide specified lines. Useful for fairleads, guides, and constraints.
- **Morison Element** -- Collections of cylinders rigidly attached to a 6D buoy that attract additional hydrodynamic loads. Can also be attached to vessels.
- **Shape** -- Elastic solids that the buoy can contact. Contact forces are calculated per vertex using penetration depth and contact area with Coulomb friction.
- **Turbine** -- Shares wing type definitions with 6D buoys. Turbine blades use wing types for segment aerodynamic properties including unsteady aerodynamics.
- **Constraint** -- The modern replacement for historical 6D buoy workarounds (connecting line ends for moment transfer, providing frames of reference).

## Common Workflows

### 1. Creating a Lumped Buoy for a simple mid-water float

1. Set buoy type to Lumped Buoy.
2. Define Volume and Height of the buoy.
3. Set the Centre of volume relative to buoy axes.
4. Set Mass and Mass moments of inertia.
5. Set Centre of mass.
6. Define drag areas and drag coefficients for each axis direction.
7. If added mass is significant, set hydrodynamic mass (or use ~ for displaced mass) and Ca/Cm coefficients.
8. Set connection to Free (or Anchored if fixed position).
9. Run static analysis with all DOF included to find equilibrium.

### 2. Setting up a Spar Buoy with hydrodynamic properties

1. Start with a simple model containing only the spar buoy (no lines, no waves, no current).
2. Set applied loads, Munk moment coefficient, and drag/added mass data all to zero initially.
3. Define the geometry: set stack base centre and create cylinders with lengths and diameters to represent the buoy shape. Use multiple short cylinders even where diameter is constant for better accuracy.
4. Set mass, mass moments of inertia, and centre of mass.
5. Set initial position to expected equilibrium draught. Verify that the buoy floats correctly by running with DOF in statics set to None and checking that Z position remains stable.
6. Check stability by tilting the buoy (e.g. Rotation 2 = 10 deg) and verifying it rights itself.
7. Set added mass coefficients: 1.0 for $x$ and $y$ (standard cylinder value), and estimate $z$ added mass from published literature (DNV rules, Barltrop & Adams 1991).
8. Set drag data: for spar buoys, set drag areas per cylinder based on exposed areas when fully submerged. For discus/CALM buoys, calibrate against real test data.
9. Calibrate heave and pitch decay rates against model tests or full-scale measurements.

### 3. Adding Wings to a 6D Buoy

1. First define a Wing Type with the lift, drag, and moment coefficient tables as functions of incidence angle.
2. Add a wing to the buoy: set its span and chord dimensions.
3. Position the wing centre relative to buoy axes (should be at the centre of pressure).
4. Set orientation: first choose azimuth and declination to point $W\urm{z}$ in the desired direction, then set gamma for the wing pitch. Use local axes display to verify.
5. Assign the wing type.
6. Ensure coefficients are defined for the full range -90 to +90 degrees, with zero lift and moment at the extremes.

### 4. Connecting lines to a 6D buoy

1. Set the buoy connection type to Free (or the appropriate type).
2. In the line data, set the end connection to connect to the buoy.
3. Lines can connect at an offset position on the buoy, allowing spaced connection points to study line clashing.
4. Connection force and moment results on the buoy include structural and added inertial loads, making them suitable for sea fastening calculations.

## Gotchas & Notes

### Surface-Piercing Accuracy

- **Lumped buoy surface-piercing is unrealistic.** The model treats the buoy as a vertical stick of given height for buoyancy purposes, with buoyancy varying linearly with vertical position regardless of orientation. It provides no contribution to roll or pitch stiffness from free surface effects. For accurate surface-piercing modelling, use a spar buoy or towed fish.
- **Spar buoys and towed fish** calculate surface-piercing effects per-cylinder based on the actual intersection of each cylinder with the instantaneous water surface, accounting for cylinder orientation in the wave. This correctly captures heave stiffness and righting moments in pitch and roll.

### Vessel vs 6D Buoy

- 6D buoys are for the **drag/inertia regime** where Morison's equation applies (diameter << wavelength). Vessels are for the **diffraction regime**. If you need wave-frequency RAOs for a surface-piercing body, a Vessel is generally more appropriate.
- Spar buoys have **limited diffraction capability** through the RAOs & matrices option, but this is only available for spar buoys (not towed fish or lumped buoys).

### Contact Force Behaviour

- Contact forces are calculated per vertex. For a **lumped buoy**, you specify the vertices. If no vertices are specified, the buoy will not react to contact with the seabed or elastic solids.
- For **spar buoys and towed fish**, vertices used for contact are those automatically created for the **draw square cylinders** drawing option, even if draw circular cylinders is selected.
- Setting total contact area to zero **disables all contact forces** for the buoy.
- Reaction force at each vertex uses the total contact area divided equally among all vertices: $a = a_t / (\text{number of vertices})$.

### Slam Force Limitations

- **Lumped buoy constant slam**: Slam area is ramped up over the first 10% of passage and down over the last 10% to avoid force discontinuities. The total slam impulse is correct but instantaneous forces are approximate.
- **Variable slam data** imputes a circular cylindrical geometry to lumped buoys. The half-span is constant and equal to half the user-specified height.
- **Spar buoys/towed fish** do not need slam ramping because the waterplane area naturally varies continuously as the buoy enters/exits the water.
- **Hollow spar buoys**: The waterplane area for slam uses $A_w = A_o - |\cos\theta| A_i$, a heuristic that varies continuously between sensible limits (annulus-only when entering end-on, full cylinder when entering side-on).
- For variable slam data with hollow buoys, the user must account for hollowness in their data since OrcaFlex calculates total volume from the outer diameter.

### Hydrodynamic Moment Caution

- The sea is treated as irrotational, so fluid angular velocity and angular acceleration are zero. Hydrodynamic moments are calculated based on buoy angular velocity/acceleration only.
- **If in doubt, set moment terms to zero.** For a spar buoy with multiple cylinders, moments arise naturally from the distribution of hydrodynamic forces along the buoy axis.

### Wing Behaviour

- Wing loads depend **only on incidence angle**, not on in-plane angle of attack. The same lift/drag/moment coefficients are used regardless of whether flow hits the front, side, or back of the wing. Check the **beta angle result** to verify in-plane attack angles stay within the range of your data.
- **Wing surface-piercing** (breaking the surface) uses simple proportion wet scaling. True effects like planing and slamming on wings are not modelled.
- Wings have **no mass, added mass, or buoyancy** -- these must be added to the buoy properties.
- For $\alpha = \pm 90\degree$, lift and moment coefficients **must be zero** -- this is enforced by OrcaFlex because the direction of these loads is ill-defined.

### Cylinder Modelling

- **Cylinder numbering** is backwards along the axis. For a spar buoy, cylinder 1 is at the base (lowest $z$) and appears at the bottom of the data table.
- **Use more short cylinders** even where diameter is constant -- more cylinders give more accurate results at the cost of computation speed.
- **Hollow cylinders** (inner diameter > 0): The trapped sea water adds inertia normal to the cylinder axis but NOT axially (water is free to flow axially). For axial reference fluid mass, only the annulus mass is counted.

### RAOs & Matrices Mode (spar buoy only)

- Buoyancy is calculated using the **mean water level**, not the instantaneous wave surface, excluding wave-related buoyancy effects (assumed to be in the RAOs).
- **Drag is also calculated using mean water level**, even though nonlinear drag cannot be fully accounted for in linear RAOs.
- Added mass effects are always calculated using acceleration **relative to earth**, even if current acceleration is non-zero.

### Variable Added Mass

- **Frequency-dependent.** Use data corresponding to the response frequency of your model. High-frequency limit data (e.g. DNV RP-H103 Fig 3.2.13) may be inappropriate.
- Must provide at least two values of normalised submergence $\hovers$. The smallest must be -1 (cylinder about to enter water) with $\Ca = 0$.

### Damping Reference Frame

- **Damping relative to Earth**: Models wave radiation damping. Uses buoy velocity relative to earth.
- **Damping relative to Fluid**: Models skin friction damping. Uses buoy velocity minus fluid velocity (current + waves).
- For RAOs & matrices mode with damping relative to fluid, the fluid velocity from waves is excluded (assumed included in RAOs); only current velocity is subtracted.

### Historical Uses / Constraints

- 6D buoys were historically used to connect line ends for moment transfer or as frames of reference. **Constraint objects are now the preferred approach** for these tasks.
- The **"give buoy negligible properties"** button sets type to lumped buoy and zeroes all lumped buoy properties, useful for purely kinematic uses.

### Munk Moment

- Only well-defined for a **fully-submerged** body. For surface-piercing buoys, set this coefficient to zero.
- For bluff bodies, flow separation reduces the Munk moment below the potential flow prediction. A non-zero value is only appropriate for slender bodies in near-axial, fully-submerged flow.

### Solver Convergence

- Characteristic length and characteristic force scales (on the all objects data form) directly affect the convergence criteria of iterative solvers. For models with convergence difficulties, adjusting these scales may help.

## See Also

- [[../entities/Line.md]] -- Lines connect to 6D buoys; connection loads include structural and added inertia
- [[../entities/Vessel.md]] -- Vessel vs 6D buoy: when diffraction dominates, use a Vessel
- [[../entities/Wing.md]] -- Wings attach to 6D buoys for hydrodynamic/aerodynamic lift
- [[../entities/Support.md]] -- Supports rigidly fixed to 6D buoys guide and contact lines
- [[../entities/Shape.md]] -- Elastic solids that 6D buoys can contact
- [[../entities/MorisonElement.md]] -- Morison elements can be rigidly attached to 6D buoys
- [[../entities/Turbine.md]] -- Wind turbines share wing type definitions with 6D buoy wings
- [[../concepts/6dbuoy-theory.md]] -- Theory of 6D buoy added mass, damping, drag, slam, and contact forces
