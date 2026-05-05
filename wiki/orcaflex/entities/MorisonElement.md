---
title: "MorisonElement"
product: "OrcaFlex"
type: entity
category: "object"
topics: ["morison-element", "hydrodynamics", "drag", "added-mass", "fluid-inertia", "cross-flow", "cylinder", "vessel", "6d-buoy", "morison-equation", "proportion-wet"]
source_pages:
  - "orcaflex/source-summaries/Morisonelements.md"
  - "orcaflex/source-summaries/Morison'sequation.md"
  - "orcaflex/source-summaries/6Dbuoys,Morisonelements.md"
  - "orcaflex/source-summaries/Vesseldata,Morisonelements.md"
related_entities:
  - "../entities/Vessel.md"
  - "../entities/6DBuoy.md"
  - "../entities/Line.md"
related_concepts: []
---
# Morison Element

## Overview

A Morison Element in OrcaFlex is a cylinder rigidly attached to a Vessel or 6D Buoy (the "owner") that attracts hydrodynamic forces according to Morison's equation. Collections of these cylinders provide a way to model hydrodynamic loads on structural members that are not part of the owner's intrinsic hydrodynamic description -- for example, truss members, bracing, legs, or other appendages on a floating structure. The functionality is identical regardless of whether the owner is a Vessel or a 6D Buoy.

Each Morison element is a straight cylinder defined by its end positions (relative to the owner), its length, and a number of segments into which it is discretised. The hydrodynamic forces -- drag, added mass, and fluid inertia -- are calculated separately for each sub-element (segment) and applied at the sub-element centre. The element's hydrodynamic properties are defined by a **Morison Element Type**, a reusable data set specifying drag diameters, drag coefficients, added mass coefficients, and fluid inertia coefficients.

Morison elements apply the extended form of Morison's equation, which decomposes the hydrodynamic force into a **drag component** (quadratic in relative velocity, using the cross-flow principle) and an **inertia component** (Froude-Krylov force minus added mass force, both proportional to acceleration). Coefficients can be constant or variable with Reynolds number (drag) or normalised submergence (added mass), and the convenient `~` convention links related coefficients to reduce data entry.

## Purpose and Typical Use

Morison elements are used whenever the owner body has hydrodynamic appendages that are not adequately represented by its primary hydrodynamic model:

- **Vessel appendages**: Truss structures, columns, legs, bracing members, or moonpool walls that are not included in the vessel's diffraction analysis data. Adding them as Morison elements captures their drag and inertia contributions without requiring a full diffraction re-analysis.
- **Subsea structures on 6D buoys**: Additional cylindrical members on a manifold, template, or frame modelled as a 6D buoy. The buoy itself provides the base hydrodynamic properties; Morison elements add the forces on individual structural members.
- **Jacket structures**: The individual legs and bracing of a jacket can be modelled as Morison elements on a vessel (representing the topside) to capture local hydrodynamic loading in the drag/inertia regime.
- **Riser guides and I-tubes**: Vertical or inclined tubular guides on a vessel that experience wave and current loading.

Morison elements complement the owner's primary hydrodynamics: for a Vessel, they add drag/inertia forces to the diffraction-based model; for a 6D Buoy, they add forces beyond those on the buoy's own cylinders (in the case of spar buoys/towed fish) or abstract geometry (lumped buoys).

## Key Properties

### Morison Element Data (per element)

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Element type | reference | Morison element type defining the hydrodynamic force data | Yes | -- |
| Position (x, y, z) | length | End A position relative to owner origin, in owner axes | Yes | -- |
| Orientation -- azimuth | angle | Azimuth of the element $z$-axis (from end A towards end B) relative to owner axes | Yes | -- |
| Orientation -- declination | angle | Declination of the element $z$-axis relative to owner axes | Yes | -- |
| Orientation -- gamma | angle | Rotation about the element $z$-axis defining the $x$ and $y$ normal directions | Yes | -- |
| Length, $L$ | length | Length of the element | Yes | -- |
| Number of segments, $N$ | integer | Number of sub-elements the element is divided into for force calculation | Yes | -- |

Each element is discretised into $N$ sub-elements of length $l = L/N$. Hydrodynamic forces are calculated separately for each sub-element and applied at its centre. This discretisation captures the variation of wave kinematics along the element length and the varying submergence for surface-piercing elements.

### Morison Element Type Data

The element type holds the hydrodynamic force and drawing data, shared across multiple elements.

**Drag data**:

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Normal drag diameter, $\dn$ | length | Diameter for normal drag area | Yes | -- |
| Axial drag diameter, $\da$ | length | Diameter for axial drag area; ~ uses $\dn$ | No | ~ |
| Drag coefficient, $\CDx$ | dimensionless or variable | Drag coefficient in element $x$-direction; constant or variable with Reynolds number | Yes | -- |
| Drag coefficient, $\CDy$ | dimensionless or variable | Drag coefficient in element $y$-direction; ~ means same as $\CDx$ | No | ~ |
| Drag coefficient, $\CDz$ | dimensionless | Drag coefficient in element $z$ (axial) direction; constant only | Yes | -- |

**Hydrodynamic diameters** (entirely independent from drag diameters):

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Normal hydrodynamic diameter, $h_n$ | length | Used to define the element displaced volume (as a circular cross-section); can be replaced by direct cross-section area input | Yes | -- |
| Axial hydrodynamic diameter, $h_a$ | length | Used for axial displaced volume; ~ uses $h_n$ | No | ~ |
| Cross-section area | area | Direct input of cross-section area; if provided, $h_n$ updates to the corresponding circle diameter | No | -- |

**Added mass and fluid inertia coefficients**:

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Added mass coefficient, $\Cax$ | dimensionless or variable | Added mass coefficient in element $x$-direction; constant or variable with normalised submergence | Yes | -- |
| Added mass coefficient, $\Cay$ | dimensionless or variable | Added mass in $y$-direction; ~ means same as $\Cax$ | No | ~ |
| Added mass coefficient, $\Caz$ | dimensionless | Added mass in $z$ (axial) direction; constant only | Yes | -- |
| Fluid inertia coefficient, $\Cmx$ | dimensionless or ~ | Fluid inertia in $x$-direction; ~ instructs OrcaFlex to use $\Cm = 1 + \Ca$ | No | ~ |
| Fluid inertia coefficient, $\Cmy$ | dimensionless or ~ | Fluid inertia in $y$-direction; ~ uses $\Cm = 1 + \Ca$ | No | ~ |
| Fluid inertia coefficient, $\Cmz$ | dimensionless or ~ | Fluid inertia in $z$-direction; ~ uses $\Cm = 1 + \Ca$ | No | ~ |

When $\Cmx$, $\Cmy$, or $\Cmz$ are set to `~`, OrcaFlex calculates the fluid inertia coefficient as $\Cm = 1 + \Ca$ using the corresponding added mass coefficient. If that added mass coefficient is variable (e.g., with normalised submergence), the fluid inertia coefficient will also vary accordingly.

## Forces and Modelling

### Drag: Cross-Flow Principle

Each sub-element experiences drag forces calculated using the cross-flow principle. The relative fluid velocity $\vec{v}\urm{r}$ at the sub-element centre is decomposed into components normal to the element axis ($\vn = \vx + \vy$) and parallel to the axis ($\vz$). The drag force in element local coordinates is:

$$\begin{aligned}
    \fDx &= \tfrac12\, p\urm{w}\, \rho\, \dn\, l\, \CDx\, \vx\, \lvert\vn\rvert \\[4pt]
    \fDy &= \tfrac12\, p\urm{w}\, \rho\, \dn\, l\, \CDy\, \vy\, \lvert\vn\rvert \\[4pt]
    \fDz &= \tfrac12\, p\urm{w}\, \rho\, \pi\,\da\, l\, \CDz\, \vz\, \lvert\vz\rvert
\end{aligned}$$

where $p\urm{w}$ is the proportion wet, $\rho$ is the water density, and $l$ is the sub-element length. The axial drag uses the projected circular area $\pi \da l$ rather than the rectangular area used for normal drag.

### Added Mass and Fluid Inertia

For constant coefficients, the added mass force on each sub-element (in element local coordinates) is:

$$\begin{aligned}
    \fAx &= \Cmx\Delta\, \afx - \Cax\Delta\, \aex \\
    \fAy &= \Cmy\Delta\, \afy - \Cay\Delta\, \aey \\
    \fAz &= \Cmz\Delta\, \afz - \Caz\Delta\, \aez
\end{aligned}$$

where $\Delta$ is the mass of fluid displaced by the sub-element (from the hydrodynamic diameters), $\vec{a}\urm{f}$ is the fluid acceleration relative to earth, and $\vec{a}\urm{e}$ is the sub-element acceleration relative to earth.

This formulation corresponds to the extended Morison equation:

$$\vec{f} = (\Cm\Delta\, \vec{a}\urm{f} - \Ca\Delta\, \vec{a}\urm{b}) + \text{drag}$$

and when $\Cm = 1 + \Ca$ (the `~` convention), it simplifies to:

$$\vec{f} = (\Delta\, \vec{a}\urm{f} + \Ca\Delta\, \vec{a}\urm{r}) + \text{drag}$$

where $\vec{a}\urm{r} = \vec{a}\urm{f} - \vec{a}\urm{b}$ is the fluid acceleration relative to the body. The Froude-Krylov component $\Delta\vec{a}\urm{f}$ represents the force that would act on an equivalent volume of undisturbed water; the added mass component $\Ca\Delta\vec{a}\urm{r}$ represents the force due to fluid flow distortion by the body.

### Submergence Treatment

For elements piercing the sea surface, the proportion wet $p\urm{w}$ is calculated using the same method as for lines, based on the sub-element circumference determined by the normal hydrodynamic diameter $h_n$. For constant added mass coefficients, the displaced mass $\Delta$ is the instantaneous displaced mass accounting for surface piercing via proportion wet.

When added mass coefficients are **variable** (with normalised submergence), the displaced mass $\Delta$ is instead taken from the **total reference volume** -- proportion wet is not used for $\Delta$. The force variation due to submergence is assumed to be accounted for within the variable coefficient data itself.

### Wave Kinematics

The fluid kinematics and surface elevation at each sub-element depend on the wave calculation method and disturbance vessel (if any) specified by the owner. For elements attached to a Vessel, which does not support an independent choice of wave calculation method or disturbance vessel, wave kinematics are always calculated at the element's instantaneous position (exact) in the undisturbed sea state.

## Relationships

- **[[../entities/Vessel.md|Vessel]]** -- A Vessel can be the owner of Morison elements. This is the primary mechanism for adding drag/inertia loads from structural appendages not represented in the vessel's diffraction analysis.
- **[[../entities/6DBuoy.md|6D Buoy]]** -- A 6D Buoy can be the owner of Morison elements. The functionality is identical to vessel-attached elements.
- **[[../entities/Line.md|Line]]** -- Lines also use Morison's equation for their hydrodynamic loading, but via their own line type coefficients rather than through Morison elements. The underlying theory is the same.

Morison elements are contained by their owner. Each element references a Morison Element Type for its hydrodynamic properties.

## Gotchas and Notes

### Drag and Hydrodynamic Diameters are Independent

The drag diameters ($\dn$, $\da$) and hydrodynamic diameters ($h_n$, $h_a$) are entirely separate parameters. The drag diameters control the area presented to drag forces; the hydrodynamic diameters control the displaced volume used for added mass and fluid inertia calculations. They may differ -- for example, a cylinder with marine growth may have a larger drag diameter than its structural (hydrodynamic) diameter.

### Variable Coefficients and Displaced Mass

When added mass coefficients ($\Cax$, $\Cay$) are variable with normalised submergence, OrcaFlex uses the total reference displaced mass (from the full sub-element volume) rather than the instantaneous proportion-wet-scaled mass. The variable coefficient is expected to account for the submergence variation. This differs from the constant-coefficient case, where proportion wet directly scales the displaced mass.

### Reynolds Number Dependence

Drag coefficients $\CDx$ and $\CDy$ can vary with Reynolds number. OrcaFlex calculates the Reynolds number from the relative flow velocity, the normal drag diameter $\dn$, the fluid density, and the fluid kinematic viscosity (from the environment data). The drag coefficient is then interpolated from the user-supplied table. Axial drag coefficient $\CDz$ is always constant.

### Convergence and Solver Behaviour

Morison element forces are nonlinear (quadratic drag) and can be substantial. If a model shows convergence difficulties, review the drag coefficients -- they may be unrealistically large for the flow regime. For vessels, consider whether the Morison element drag is double-counting with the vessel's own current/wind loads or manoeuvring loads.

### Not for Primary Hull Hydrodynamics

Morison elements are intended for appendages and secondary structural members. They are not a substitute for proper vessel diffraction analysis (RAOs, QTFs) or 6D buoy primary hydrodynamic properties. Using Morison elements to model a vessel's main hull in place of proper diffraction data will generally give poor results.

### Froude-Krylov and Added Mass Distinction

The term "added mass" ($\Ca\Delta$) has caused historical confusion. It is **not** a body of fluid trapped by the structure. Trapped water (in closed flooded spaces) should be treated as part of the body mass and volume, not as added mass. Added mass represents the kinetic energy of the disturbed flow field around the body and is a fluid-structure interaction effect distinct from physical entrained water.

## See Also

- [[../entities/Vessel.md]] -- common owner of Morison elements for appendage hydrodynamic loads
- [[../entities/6DBuoy.md]] -- alternative owner for Morison elements
- [[../entities/Line.md]] -- lines use the same Morison equation for their hydrodynamic loading
- [[Morisonelements.md|Morison Elements]] -- complete data reference and modelling details
- [[Morison'sequation.md|Morison's Equation]] -- theoretical foundation: original and extended forms
