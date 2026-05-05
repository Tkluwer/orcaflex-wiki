---
title: "3D Buoy"
product: "OrcaFlex"
type: entity
category: "object"
topics: ["3d-buoy", "translational-dof", "point-element", "buoyancy", "drag", "added-mass", "surface-piercing", "seabed-contact", "line-junction", "morisons-equation", "froude-krylov"]
source_pages:
  - "orcaflex/source-summaries/3Dbuoys.md"
  - "orcaflex/source-summaries/3Dbuoys,Data.md"
  - "orcaflex/source-summaries/3Dbuoytheory.md"
  - "orcaflex/source-summaries/3Dbuoys,Propertiesreport.md"
  - "orcaflex/source-summaries/3Dbuoys,Results.md"
related_entities:
  - "Line.md"
  - "Vessel.md"
  - "6DBuoy.md"
related_concepts:
  - "../concepts/morisons-equation.md"
  - "../concepts/contact-forces.md"
---
# 3D Buoy

## Overview

A **3D buoy** is a simplified point element in OrcaFlex possessing only the three translational degrees of freedom: $X$, $Y$, and $Z$ in global axes. It does not rotate -- its local axes remain permanently aligned with the global axes $\GXYZ$. It has no rotational properties whatsoever, and any moments applied to the buoy are ignored.

3D buoys can float part-submerged at the water surface or be fully submerged. They can be used independently, with no other objects connected, or they can be connected to lines, other buoys, or any connectable object.

They are deliberately less sophisticated than [[6DBuoy.md|6D buoys]] but correspondingly easier to set up. They are ideal when rotational dynamics are unimportant and a simple translational model suffices.

## Purpose and Typical Use

3D buoys are used when a full 6-DOF rigid body is unnecessary. Typical applications include:

- **Buoys at line junctions**: The classic use case -- a float at the end of a mooring line or at an intermediate connection point where you need buoyancy but do not care about buoy orientation.
- **Simple mooring floaters**: Surface floats providing restoring force through buoyancy alone.
- **Mid-water arches**: Basic submerged arch models where the buoy provides an upward force at a line node to shape the line profile.
- **Independent point objects**: Standalone objects whose only relevant degrees of freedom are their $X$, $Y$, $Z$ position.

When you need to model any of the following, use a [[6DBuoy.md|6D buoy]] instead: rotational dynamics, moments, hydrodynamic added mass and damping that depend on orientation, wings, slam forces, or wave-frequency hydrodynamic properties (lumped buoy / spar buoy types).

## Key Properties

### Identification and Analysis Control

| Property | Type | Description | Required | Default |
|----------|------|-------------|----------|---------|
| Name | Text | Identifier used to refer to the buoy | Yes | -- |
| Included in static analysis | Yes/No | Whether equilibrium position is calculated by statics; only available if connection is **free** | No | Determined by statics setup |
| Wave calculation method | Choice | Method for computing wave kinematics at the buoy; can override the environment default | No | Specified by environment |
| Disturbance vessel | Choice | Vessel whose sea state disturbance RAOs affect this buoy | No | None |

### Connection

| Property | Type | Description | Required | Default |
|----------|------|-------------|----------|---------|
| Connection | Choice | **Free**, **Fixed**, **Anchored**, or connected to another object | Yes | Free |
| Initial position | $(x, y, z)$ | Connection coordinates determining initial position of buoy origin; if free and in statics, used as initial estimate | Yes | -- |

### Physical Properties

| Property | Type | Description | Required | Default |
|----------|------|-------------|----------|---------|
| Mass | Real (mass units) | The mass of the buoy | Yes | -- |
| Volume | Real (volume units) | Used for buoyancy and added mass calculations | Yes | -- |
| Bulk modulus | Real (pressure units) | Compressibility of the buoy; $\infty$ = incompressible | No | $\infty$ (incompressible) |
| Height | Length | Vertical distance over which fluid forces ramp from zero to full as the buoy pierces the surface; symmetric about buoy origin | Yes | -- |

### Seabed and Contact

| Property | Type | Description | Required | Default |
|----------|------|-------------|----------|---------|
| Seabed friction coefficient | Real | Coulomb friction coefficient $\mu$; friction force never exceeds $\mu R$ where $R$ is the seabed reaction | No | 0 |
| Contact area | Real or `~` | Area for contact force calculation with seabed and elastic solids; `~` computes $\text{volume} / \text{height}$; zero disables contact forces | No | `~` |

### Drag (per global axis: $G\urm{X}$, $G\urm{Y}$, $G\urm{Z}$)

| Property | Type | Description | Required | Default |
|----------|------|-------------|----------|---------|
| Drag coefficient | Real | $\CD$ -- drag coefficient for each axis direction | No | 0 |
| Drag area | Real (area units) | Cross-sectional area for drag on each axis | No | 0 |

### Added Mass (per global axis: $G\urm{X}$, $G\urm{Y}$, $G\urm{Z}$)

| Property | Type | Description | Required | Default |
|----------|------|-------------|----------|---------|
| Added mass coefficient | Real | $\Ca$ -- added mass coefficient; the inertia coefficient $\Cm = 1 + \Ca$ is implied | No | 0 |

### Characteristic Scales

These do not appear on the 3D buoy data form directly but can be set on the **all objects data form**. They control solver convergence criteria.

| Property | Type | Description | Required | Default |
|----------|------|-------------|----------|---------|
| Characteristic length | Length | Reference length for convergence tolerance scaling | No | Auto |
| Characteristic force | Force | Reference force for convergence tolerance scaling | No | Auto |

## Results

Results are available for 3D buoys during and after analysis. If the buoy experiences sea state disturbance from a nearby vessel, this is accounted for in all kinematics-dependent results.

| Result | Description |
|--------|-------------|
| **X, Y, Z** | Global position of the buoy origin |
| **Velocity** | Magnitude of buoy velocity |
| **GX/GY/GZ velocity** | Velocity components in global axes |
| **Acceleration** | Magnitude of buoy acceleration |
| **GX/GY/GZ acceleration** | Acceleration components in global axes |
| **Dry length** | Length of buoy above the water surface, measured along the buoy $z$-axis ($z$-extent taken as height/2 either side of origin) |
| **Wetted volume** | Volume submerged below instantaneous water surface, calculated as $\PW\,V$ where $\PW$ is the proportion wet |
| **Sea surface Z** | Global $Z$-coordinate of the sea surface directly above or below the buoy origin |
| **Sea surface clearance** | Vertical clearance from buoy origin to instantaneous sea surface; negative values indicate submergence |
| **Sea velocity** | Magnitude and global components of water particle velocity (current + waves) at buoy position |
| **Sea acceleration** | Magnitude and global components of water particle acceleration (waves only) at buoy position |
| **Connection force** | Magnitude and global components of total force applied to the buoy by the connected object; includes structural and added inertia loads. Only available when connected. |

## Properties Report

Available from the data form popup menu, the properties report provides pre-analysis validation values:

| Property | Description |
|----------|-------------|
| Weight | Force due to gravity acting on the buoy's mass |
| Buoyancy | Weight of water displaced by the buoy's volume (nominal water density) |
| Submerged weight | Weight $-$ buoyancy |
| Mass | The buoy's mass |
| Displaced mass | Mass of water displaced by the buoy's volume (nominal water density) |
| Submerged mass | Mass $-$ displaced mass |
| **Statics force accuracy** | Reported only if buoy is included in statics. The largest out-of-balance load component considered acceptable: $\textit{tol} \times |\vec{f}_\textrm{char}|$, where _tol_ is the whole-system statics tolerance and $\vec{f}_\textrm{char}$ is calculated internally from coupled object forces. Reducing tolerance gives more accurate equilibrium but more iterations. |

## Theory

3D buoy theory is relatively simple. All fluid-related forces scale by the instantaneous **proportion wet**, $\PW$:

$$\PW = h_\mathrm{wet} / h$$

where $h_\mathrm{wet} = \frac12 h + (\text{depth of buoy origin below surface})$ (clamped to $[0, h]$), and $h$ is the buoy height. Depth is taken as negative above the surface.

### Weight

$$\vec{f}_\mathrm{w} = -m\, g\, \vec{u}_\mathrm{Z}$$

Acts vertically downwards, where $m$ is buoy mass, $g$ is gravitational acceleration, and $\vec{u}_\mathrm{Z}$ is the unit vector vertically upwards.

### Buoyancy

$$\vec{f}_\mathrm{b} = \rho\, g\, V_\mathrm{wet}\, \vec{u}_\mathrm{Z}$$

where $\rho$ is water density, $V_\mathrm{wet} = \PW\,V$ is the wetted volume, and $V$ is the buoy volume.

### Drag

Drag is computed per global axis direction using a Morison-type drag formulation:

$$\begin{aligned}
f_\mathrm{DX} &= -\PW\; \tfrac12\; \rho\; \C{DX}\, A_\mathrm{X}\, v_\mathrm{X}\, |\vec{v}| \\
f_\mathrm{DY} &= -\PW\; \tfrac12\; \rho\; \C{DY}\, A_\mathrm{Y}\, v_\mathrm{Y}\, |\vec{v}| \\
f_\mathrm{DZ} &= -\PW\; \tfrac12\; \rho\; \C{DZ}\, A_\mathrm{Z}\, v_\mathrm{Z}\, |\vec{v}|
\end{aligned}$$

where $\vec{v}$ is the buoy velocity relative to the fluid velocity, $A$ is the drag area for each axis, and $\CD$ is the drag coefficient for each axis.

### Fluid Inertia (Added Mass)

The added mass load follows the inertial portion of Morison's equation. For each axis direction, writing $\ab$ for the buoy acceleration relative to earth:

$$f_\mathrm{A} = (1 + \Ca)\,\Delta\,\af - \Ca\,\Delta\,\ab$$

where:
- $\Delta = \rho\,V_\mathrm{wet}$ is the instantaneous reference mass
- $\Ca$ is the added mass coefficient for that component
- $\af$ is the component of fluid acceleration relative to earth

The term $(1+\Ca)\Delta\af$ represents the **Froude-Krylov force** ($1 \cdot \Delta\af$) plus the added mass force ($\Ca\Delta\af$). The term $-\Ca\Delta\ab$ accounts for the increase in buoy inertia due to the added mass.

### Contact Forces

When the buoy contacts the seabed or an elastic solid (shape), it experiences a reaction force:

$$\vec{f}_\mathrm{R} = r(d)\, a\, \vec{n}$$

where $d$ is the penetration depth of the buoy origin, $r(d)$ is the reaction force per unit contact area at that penetration, $a$ is the buoy's contact area, and $\vec{n}$ is a unit vector in the reaction force direction.

If the dynamic analysis uses **explicit integration**, a damping force is also applied during contact to improve numerical stability.

**Coulomb friction** is modelled during contact. The friction force never exceeds $\mu R$, where $\mu$ is the seabed friction coefficient and $R$ is the seabed reaction force. For contact with elastic solids, the friction coefficient is taken from the friction coefficients data form.

## Relationships

### Connects To

- **Line** -- 3D buoys are commonly placed at line end connections or junctions, providing buoyancy at nodes along mooring lines, risers, or cables.
- **Any connectable object** -- via the **Connection** data setting, a 3D buoy can be attached to another object using the general object connection system.

### Affected By

- **Vessel** -- A vessel can be specified as the **disturbance vessel**, causing the buoy to experience sea state disturbance (modified wave elevation and kinematics) due to the vessel's presence.

### Complements

- [[6DBuoy.md|6D Buoy]] -- The more sophisticated alternative. A 6D buoy adds 3 rotational DOFs and supports lumped buoy, spar buoy, and towed fish types with wave-frequency hydrodynamics, wings, slam forces, and Morison element decomposition. A 3D buoy is the lightweight choice when none of those features are needed.

## Gotchas and Notes

### 3-DOF Limitation

The fundamental tradeoff: 3D buoys have no rotational degrees of freedom. They are always aligned with global axes. Any real-world effect that depends on buoy orientation -- wave radiation, direction-dependent drag anisotropy beyond the three global axes, moments from mooring attachments -- is not captured. If any of these matter, use a [[6DBuoy.md|6D buoy]].

### Moments are Silently Ignored

Moments applied to a 3D buoy are simply discarded. There is no warning or error -- the simulation proceeds as if those moments were never present. This is by design, but it means you must explicitly verify that moments are negligible for your application.

### No Rotational Results

There are no results for orientation, angular velocity, or angular acceleration. If you need to track buoy heading, pitch, or roll, you must use a 6D buoy.

### Height Crucial for Surface-Piercing

The **height** property controls the vertical distance over which fluid forces transition from zero to full effect as the buoy pierces the water surface. Setting this incorrectly will produce wrong buoyancy, drag, and added mass near the surface. The buoy is taken to be symmetric about its origin: half the height above, half below.

### Contact Area Default

Setting the contact area to `~` (the default) computes it as $\text{volume} / \text{height}$. This is usually reasonable, but verify the resulting value for extreme aspect ratios. Setting contact area to zero disables all contact forces -- the buoy will pass through the seabed and elastic solids without resistance.

### When to Use 6D Buoy Instead

Use a 6D buoy when you need **any** of:
- Rotational dynamics (pitch, roll, yaw)
- Direction-dependent hydrodynamic coefficients that vary with orientation
- Lumped buoy or spar buoy wave-frequency hydrodynamics
- Wings for hydrodynamic lift/drag
- Slam force modelling
- Morison element decomposition for resolved geometry
- Moments output for structural analysis

Use a 3D buoy when:
- You only care about $X$, $Y$, $Z$ position
- The buoy serves a simple buoyancy or drag function at a line node
- You want minimal setup complexity
- Rotations are physically negligible for your application

### Statics Convergence

When a free 3D buoy is included in the static analysis, its initial position is used only as a starting estimate. OrcaFlex iteratively moves the buoy from that position until equilibrium is found, subject to the whole-system statics tolerance. If the tolerance is too tight, convergence may fail due to finite numerical precision. The properties report shows the statics force accuracy to help diagnose convergence issues.

### Compressibility

A buoy with finite bulk modulus will experience volume changes with depth (via the buoyancy variation with depth model). Set the bulk modulus to infinity (the default) if compressibility effects are unimportant. For deeply submerged buoys with compliant construction, finite bulk modulus may significantly affect buoyancy and therefore static equilibrium.

## See Also

- [[Line.md]] -- Lines are the most common connection target for 3D buoys; buoys at line junctions provide buoyancy nodes
- [[Vessel.md]] -- Vessels can be specified as disturbance vessels affecting buoy wave kinematics
- [[6DBuoy.md]] -- The 6-DOF alternative with full rotational dynamics, used when orientation matters
