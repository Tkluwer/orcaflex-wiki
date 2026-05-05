---
title: "Wing"
product: "OrcaFlex"
type: entity
category: "object"
topics: ["wing", "6d-buoy", "lift-surface", "diverter", "hydrodynamic-lift", "drag", "pitch-moment", "incidence-angle", "wing-type", "coefficients", "proportion-wet", "wing-axes"]
source_pages:
  - "orcaflex/source-summaries/6Dbuoys,Wings.md"
  - "orcaflex/source-summaries/6Dbuoys,Wingdata.md"
  - "orcaflex/source-summaries/Wingtypedata.md"
related_entities:
  - "../entities/6DBuoy.md"
  - "../entities/Vessel.md"
  - "../entities/Line.md"
related_concepts: []
---
# Wing

## Overview

A Wing in OrcaFlex is a rectangular lift surface attached to a 6D Buoy that experiences lift force, drag force, and a pitch moment due to the relative flow of fluid past the wing. Wings are used to represent hydrodynamic lifting surfaces such as diverters, hydrofoils, fins, and control surfaces that generate directional forces on subsea equipment, as well as aerodynamic surfaces on floating structures exposed to wind.

Each wing is defined by its geometry (span and chord), its position and orientation relative to the buoy, and a reference to a **Wing Type**. The Wing Type defines the core aerodynamic/hydrodynamic properties: tables of lift coefficient $\C{l}$, drag coefficient $\C{d}$, and moment coefficient $\C{m}$ as functions of the **incidence angle** $\alpha$ -- the angle between the relative flow direction and the wing plane. Forces and moments are calculated from these coefficients using standard quadratic formulations, scaled by the wing area and fluid density.

Wings are purely hydrodynamic/aerodynamic force generators. They have no mass, added mass, or buoyancy of their own -- any inertial properties associated with the wing must be incorporated into the buoy's mass and inertia data. When a wing pierces the water surface, OrcaFlex applies a simple proportion-wet scaling that divides the load between water and air contributions, though it does not model the complex physics of planing or slamming on wings.

## Purpose and Typical Use

Wings on 6D buoys are used whenever a rigid body needs directional hydrodynamic or aerodynamic forces beyond the simple drag/inertia treatment of the buoy itself:

- **Diverters on towed fish**: Lateral lift surfaces that control the depth or lateral position of towed equipment. The wing's incidence angle is adjusted (via its gamma angle) to provide the necessary steering force.
- **Stabilising fins**: Wings that provide righting moments or damping to resist unwanted rotations of a buoy.
- **Hydrofoils on subsea structures**: Lift surfaces that generate vertical force from forward motion, useful for depth-keeping or manoeuvring.
- **Wind loads on surface buoys**: When wind loads on wings are enabled, wings above the water surface experience aerodynamic forces using air density and wind velocity. This allows modelling of wind vanes, antenna structures, or superstructure wind drag.
- **Control surfaces**: Adjustable-pitch surfaces that can be rotated (by varying the gamma angle with time or via an external function) to actively control buoy attitude.

Wing types are also shared with wind Turbines (for blade segment aerodynamic properties, including unsteady aerodynamics models), but the Wing entity itself is specific to 6D buoys.

## Key Properties

### Wing Data (per wing on a 6D buoy)

Each wing attached to a buoy has its own data.

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Name | string | Identifier for the wing | Yes | -- |
| Span | length | Wing length in the local $W\urm{z}$ direction (the principal axis) | Yes | -- |
| Chord | length | Wing width in the local $W\urm{x}$ direction (towards the leading edge) | Yes | -- |
| Centre of wing (x, y, z) | length | Position of the wing origin relative to buoy axes. This is where relative velocity is calculated and forces are applied; should be at the centre of pressure | Yes | -- |
| Azimuth | angle | First rotation (about buoy $B\urm{z}$); can be constant, variable with time, or from an external function | Yes | -- |
| Declination | angle | Second rotation (about new $W\urm{y}$); sets the $W\urm{z}$ direction; constant, variable, or external function | Yes | -- |
| Gamma | angle | Third rotation (about final $W\urm{z}$); adjusts wing pitch; constant, variable, or external function | Yes | -- |
| Wing type | reference | Wing type defining the lift, drag, and moment coefficient tables | Yes | -- |

### Wing Orientation Sequence

The orientation of the wing local axes $\Wxyz$ relative to the buoy axes $\Bxyz$ is defined by three successive Euler rotations:

1. Start with $\Wxyz$ aligned with $\Bxyz$.
2. Rotate about $B\urm{z}$ by the **azimuth** angle.
3. Rotate about the new $W\urm{y}$ by the **declination** angle. This sets the final direction of $W\urm{z}$, the principal wing axis.
4. Rotate about the final $W\urm{z}$ by the **gamma** angle. This adjusts the wing pitch about its principal axis.

Positive angles indicate clockwise rotation when looking along the axis of rotation. The recommended workflow: first set azimuth and declination to point $W\urm{z}$ in the desired direction (using local axes display to verify), then set gamma for the correct pitch.

### Wing Axes Convention

- $W\urm{y}$ is normal to the wing surface and points towards the **positive side** of the wing -- the side towards which positive lift forces act.
- $W\urm{x}$ and $W\urm{z}$ lie in the wing plane. The wing is a rectangle in the $W\urm{xz}$ plane.
- $W\urm{z}$ is the principal axis about which the wing can be pitched via gamma.
- $W\urm{x}$ is normally towards the **leading edge**. With this arrangement, increasing gamma moves the leading edge in the direction of positive lift.

### Wing Type Data (shared across wings and turbines)

A Wing Type is a named set of coefficient tables, shared by all wings and turbine blade segments that reference it.

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Name | string | Identifier for the wing type | Yes | -- |
| Incidence angle, $\alpha$ | angle (table column) | Angle between relative flow and the wing surface; table must span -90 to +90 degrees | Yes | -- |
| Lift coefficient, $\C{l}(\alpha)$ | dimensionless (table) | Steady lift coefficient; **must be zero at $\alpha = \pm 90\degree$** (enforced by OrcaFlex) | Yes | -- |
| Drag coefficient, $\C{d}(\alpha)$ | dimensionless (table) | Steady drag coefficient; cannot be negative (enforced) | Yes | -- |
| Moment coefficient, $\C{m}(\alpha)$ | dimensionless (table) | Steady moment coefficient; **must be zero at $\alpha = \pm 90\degree$** (enforced) | Yes | -- |

The **graph** button displays the coefficient curves for visual inspection. Linear interpolation is used for angles between the tabulated values.

Wing types also contain unsteady aerodynamics (UA) parameters for use with wind turbines (UA enabled, alpha0, Cd0, Cm0, Cn1, Cn2, Cn_alpha, Strouhal number, cutout angle, filter cutoff) and drawing options for wings on buoys (wing type pen, shaded drawing file, draw size, culling mode, mirror in plane, shaded drawing origin and orientation). These UA and drawing parameters are covered in the [[Wingtypedata.md|Wing Type Data]] source summary.

## Forces and Moments

The loads applied to a wing are calculated from the relative flow at the wing centre.

**Lift force** (applied at wing centre, at 90 degrees to the relative flow in the plane of the flow vector and $W\urm{y}$):

$$f\urm{L} = \frac12 p\, \C{l}(\alpha)\, \rho\, a\, |\vec{v}|^2$$

**Drag force** (applied at wing centre, in the direction of relative flow):

$$\vec{f}\urm{D} = \frac12 p\, \C{d}(\alpha)\, \rho\, a\, \vec{v}\,|\vec{v}|$$

**Moment** (about the axis in the wing plane at 90 degrees to the relative flow):

$$m = \frac12 p\, \C{m}(\alpha)\, \rho\, a\, |\vec{v}|^2\, c$$

where $p$ is the proportion wet (or proportion dry for air loads), $\rho$ is the fluid density (sea water or air), $a$ is the wing area (span $\times$ chord), $\vec{v}$ is the relative flow velocity at the wing centre, and $c$ is the wing chord.

**Fluid determination**: If the wing is fully below the instantaneous water surface, sea density and velocity are used. If fully above the surface and wind loads on wings are enabled, air density and velocity are used. When partially submerged, sea loads are scaled by the proportion wet $\PW$ and air loads (if enabled) are scaled by $1-\PW$ (the proportion dry). The proportion wet is calculated assuming a planar sea surface at the wing origin.

## Relationships

- **[[../entities/6DBuoy.md|6D Buoy]]** -- Wings are attached to 6D buoys only. Each wing's position and orientation is defined relative to the buoy axes, and all wing loads contribute to the total force and moment on the buoy.
- Wing Type -- Each wing references a Wing Type that defines its lift, drag, and moment coefficient curves. Multiple wings (on different buoys) can share the same wing type. Wing types are also shared with Turbine blade segments for aerodynamic properties.

Wings are contained by their parent 6D buoy. They reference, but do not contain, a Wing Type.

## Gotchas and Notes

### No Mass, Added Mass, or Buoyancy

Wings are purely force-generating surfaces. They contribute no mass, added mass, or buoyancy to the system. Any inertial or buoyancy effects associated with the wing structure must be manually added to the parent buoy's mass, inertia, and volume data.

### Incidence Angle Dependence Only

Wing lift, drag, and moment are assumed to depend **only on the incidence angle** $\alpha$ (the angle of the flow relative to the wing plane). The in-plane angle of attack -- whether the flow hits the front, side, or back of the wing -- does not affect the coefficients used. OrcaFlex applies the same lift, drag, and moment coefficients regardless of in-plane direction, even though real wing data typically applies only over a limited range of in-plane angles. Use the **beta angle result** to check whether the in-plane attack angle stays within the range of your data.

### Coefficient Constraints at $\pm 90\degree$

At $\alpha = \pm 90\degree$, the direction of lift and moment is ill-defined. OrcaFlex enforces that both $\C{l}$ and $\C{m}$ must be zero at these extremes. The drag coefficient $\C{d}$ cannot be negative at any angle. An error is reported if the first and last angles in the coefficient table are not exactly -90 and +90 degrees respectively.

### Surface-Piercing Simplification

The proportion-wet scaling used for surface-piercing wings is a simple geometrical approximation. True effects of a wing breaking the water surface -- such as planing, ventilation, or slamming -- are not modelled for wings. (Slam loads on the 6D buoy itself can be included separately.) Wing results relating to fluid flow are always reported for the **principal fluid**: air if the proportion dry exceeds 0.5 and wind loads on wings are enabled, otherwise sea.

### Centre of Pressure vs Centre of Area

The wing centre (where relative velocity is calculated and forces are applied) should normally be positioned at the aerodynamic **centre of pressure**, which may differ from the geometric centre of area. OrcaFlex draws the wing as a simple rectangle centred on this point regardless, so the visual representation may not align with the physical pressure distribution.

### Shared Wing Types with Turbines

Wing types are shared between 6D buoy wings and wind turbine blade segments. However, the unsteady aerodynamics (UA) parameters in the wing type data apply only to turbines. Wings on 6D buoys use only the steady coefficient tables ($\C{l}$, $\C{d}$, $\C{m}$ vs $\alpha$) and ignore the UA parameters.

## See Also

- [[../entities/6DBuoy.md]] -- the only object type that can host wings
- [[../entities/Turbine.md|Turbine]] -- wind turbines share wing type definitions with 6D buoy wings
- [[Wingtypedata.md|Wing Type Data]] -- complete wing type data reference including UA parameters and drawing
- [[6Dbuoys,Wings.md|6D Buoys: Wings]] -- wing force equations and fluid determination in detail
- [[6Dbuoys,Wingdata.md|Wing Data]] -- per-wing data fields and orientation sequence
