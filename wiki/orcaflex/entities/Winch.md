---
title: "Winch"
product: "OrcaFlex"
type: entity
category: "object"
topics: [winch, tension-control, length-control, payout, haul-in, winch-wire, winch-drive, deadband, stiffness, damping, offshore-operations, installation-analysis]
source_pages:
  - "orcaflex/source-summaries/Winches.md"
  - "orcaflex/source-summaries/Winches,Data.md"
  - "orcaflex/source-summaries/Winches,Control.md"
  - "orcaflex/source-summaries/Winches,Driveunit.md"
  - "orcaflex/source-summaries/Winches,Results.md"
  - "orcaflex/source-summaries/Winches,Wireproperties.md"
  - "orcaflex/source-summaries/Winchtheory.md"
related_entities:
  - "orcaflex/entities/Line.md"
  - "orcaflex/entities/Vessel.md"
  - "orcaflex/entities/6DBuoy.md"
  - "orcaflex/entities/Link.md"
related_concepts:
  - "orcaflex/concepts/winch-control.md"
---
# Winch

## Overview

A Winch in OrcaFlex models a tension-controlled or speed-controlled winch mechanism that pays out or hauls in line during a simulation. It connects two or more points in the model by a massless winch _wire_, fed from a winch _inertia_ (typically representing a winch drum) which is driven by a winch _drive_ (typically representing the hydraulics that power the drum).

The winch is fundamentally a boundary condition on a line: rather than modelling the full winch hydraulics and mechanics in a separate tool, OrcaFlex embeds a winch model that can produce realistic payout/haul-in behaviour, including drive deadband, stiffness, damping, drag, and rotational inertia. The winch wire is massless and does not experience hydrodynamic loading -- it is purely a tension-transmitting element whose length changes according to the winch control mode.

Two types of winch are available: **simple** and **detailed**. Simple winches assume negligible inertia and a perfect drive that instantaneously achieves the requested constant tension or speed. Detailed winches include the performance characteristics of the drive system, requiring more data but capturing realistic deviations from the constant-tension or constant-speed ideal.

## Purpose and Typical Use

Winches are used for offshore operations where line must be paid out or hauled in under controlled conditions:

- **Installation analysis**: Lowering subsea equipment from a vessel, where the winch controls the descent speed and tension of the lifting wire.
- **Line deployment and recovery**: Controlled payout and haul-in of mooring lines, umbilicals, or cables.
- **Tension control**: Maintaining a target tension in a line despite vessel motions, such as active heave compensation systems.
- **Constant-speed operations**: Scenarios where the winch runs at a fixed payout rate regardless of tension, such as controlled lowering.

Winches bridge the gap between a fixed-length line and a fully dynamic winch model. They complement the Line object by providing the mechanism that feeds line into or out of the system. For scenarios where the winch behaviour is secondary -- where you just need a line that stretches under load -- a simple fixed connection may suffice. Winches become essential when the length of the line changes during the simulation as part of the operation being studied.

The simple winch is recommended in early design stages when the specific winch model has not yet been selected, when the duty is light enough that the drive will perform close to the constant-tension or constant-speed ideal, or when drive data are simply not available. The detailed winch is appropriate when measured or manufacturer data exist for deadband, stiffness, damping, and drag, and when the deviation from ideal performance is expected to significantly affect results.

## Key Properties

### Winch Data

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Name | text | Used to refer to the winch | Yes | -- |
| Type | simple / detailed | Simple (perfect drive, zero inertia) or detailed (realistic drive) | Yes | simple |

### Connections

The massless winch wire connects at least two objects: one at each end of the wire. Each connection can be **fixed**, **anchored**, or connected to another object. Connection coordinates ($x$, $y$, $z$) define the initial position of each connection point.

If more than two connections are specified, the winch wire passes from the first connection to the last via the given intermediate points. At intermediate connections the wire slides freely as if passing over a small **frictionless pulley** at each point. The wire tension on either side of each intermediate point is applied to that point; if the point is offset on the object involved, this also generates an applied moment.

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Connection N | connection ref | Object and position for each winch wire endpoint/intermediate | Yes (min 2) | -- |

### Release

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Release at start of stage | integer or '~' | Stage number at which the winch releases; once released it applies no forces | No | '~' (never released) |

### Wire Properties (Detailed Winches)

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Wire Stiffness ($k$) | positive real | Elastic stiffness; $t = k\epsilon$ where $\epsilon$ is wire strain | Yes | -- |
| Wire Damping ($c$) | real | Stiffness-proportional material damping; $t = c k \,\dot{\epsilon}$ | Yes | -- |
| Winch Inertia ($m$) | real | Linear inertia resisting payout-rate changes (force control mode only); set to zero to omit inertia | Yes | -- |

**Winch inertia conversion**: To model the rotational inertia $I$ of a winch drum of radius $r$, set $m = I/r^2$. The winch inertia does _not_ directly resist acceleration of the connection points. To include the true translational inertia of the winch drive, drum, and wire, increase the masses of the connected objects. Setting inertia to a very small (but non-zero) value can introduce very short natural periods, forcing tiny time steps. Setting it to exactly zero avoids this by omitting the inertia from the system entirely.

### Drive Unit (Detailed Winches Only)

Drive unit data apply to detailed winches. The drive operates in one of two classes depending on the control mode:

- **Length control**: For constant-speed winches. Tension in the wire is governed by the stretched length and the wire stiffness/damping properties.
- **Force control**: For nominally constant-tension winches. Models realistic hydraulic drive behaviour.

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Deadband ($d$) | real | +/- deadband applied to drive force between haul-in and payout | Yes | -- |
| Stiffness ($s$) | real | Rate at which zero-velocity drive force varies with total unstretched length paid out (e.g. hydraulic accumulator stiffness) | Yes | -- |
| Damping haul-in ($c_i$) | real | Linear damping coefficient for haul-in; force proportional to haul-in velocity | Yes | -- |
| Damping payout ($c_o$) | real | Linear damping coefficient for payout; force proportional to payout velocity | Yes | -- |
| Drag haul-in ($d_i$) | real | Quadratic drag coefficient for haul-in; force proportional to haul-in velocity squared | Yes | -- |
| Drag payout ($d_o$) | real | Quadratic drag coefficient for payout; force proportional to payout velocity squared | Yes | -- |

### Control Modes

Winch control falls into two broad classes: **length control** and **tension control**. Within each, several specific modes are available, and control can be set for the whole simulation or individually by stage (except in statics, where only specified-length and specified-tension are allowed).

#### Length Control Modes

| Mode | Description | Scope |
|------|-------------|-------|
| Specified length | Unstretched length of wire out; drive is locked | Statics only |
| Specified payout | Length to pay out (+) or haul in (-) at constant rate | By stage |
| Specified payout rate | Rate at which wire is paid out (+) or hauled in (-) | Whole simulation / by stage |
| Specified payout rate change | Change in the payout rate (typically gives smoother response) | By stage |
| Length at stage end | Length of winch wire at the end of the given stage | By stage |

#### Tension Control Modes

| Mode | Description | Scope |
|------|-------------|-------|
| Specified tension | Actual tension (simple winches) or target tension (detailed winches) | Whole simulation / statics |
| Specified tension change | Change in tension over the stage or simulation | By stage |
| Specified tension rate of change | Rate of change of tension | By stage |

**Important**: Tension changes in by-stage control are applied instantly at the start of each stage. This can apply a shock load that may, if large enough, destabilise the simulation.

### Available Results

| Result | Description |
|--------|-------------|
| X, Y, Z | Global coordinates of a specified connection point |
| Tension | Tension in the winch wire |
| Length | Unstretched length of wire paid out |
| Stretched Length | Total distance between connection points |
| Velocity | Rate of payout (positive = paying out, negative = hauling in) |
| Azimuth, Declination | Direction angles of wire between final two connection points, relative to global axes |
| Connection Force | Magnitude of connection force at a specified connection point |
| Connection GX/GY/GZ | Connection force components in global axes |
| Connection Lx/Ly/Lz | Connection force components in local axes of the connected object |

The sign convention for connection force is that reported forces are those applied **by** the winch **to** the object.

## Relationships

- **Line**: The winch wire is analogous to a Line segment. In some configurations a winch is connected to a Line to model wire feeding onto a drum. Both are tension-transmitting elements, but the winch wire is massless and its length is actively controlled.
- **Vessel**: Winches are commonly mounted on vessels and connect the vessel to subsea equipment, mooring lines, or anchors. The winch connection on a vessel may be at an offset position, generating a moment on the vessel.
- **6D Buoy**: Winches can connect to 6D buoys, for example in buoy-lowering operations where the winch controls the deployment line.
- **Link**: Both winches and links connect objects via tension-only or tension/compression elements, but a winch is an actively controlled, wire-based mechanism while a link is a passive spring/damper.
- **Object connections**: Winches use the same connection system as other OrcaFlex objects (fixed, anchored, or connected to another object with offset coordinates).

## Gotchas and Notes

**Simple vs. detailed choice**: Do not use detailed winches unless you have measured drive system data and believe that drive performance significantly deviates from the ideal. A simple winch is almost always the right starting point. Using a detailed winch with poorly estimated parameters can produce less accurate results than a simple winch.

**Tension vs. length control confusion**: In length control, the winch tension is a _result_ governed by the stretched length and wire stiffness. In tension control, the length becomes a _result_ while tension is the specified input. Choosing the wrong class will produce nonsensical results if your mental model does not match the control mode.

**Shock loads from stage changes**: When switching tension control values by stage, the change is instantaneous. If you specify a large tension jump at a stage boundary, expect a high-frequency transient. Ramp the change over time or use smaller increments across multiple stages if stability is a problem.

**Inertia and time-step explosion**: Setting winch inertia $m$ to a very small non-zero value introduces a system with an extremely short natural period. OrcaFlex will need correspondingly tiny time steps, causing long run times. Set inertia to exactly zero unless you have a specific reason to model inertial effects.

**Zero-inertia solver constraint**: When inertia is zero in a detailed tension-controlled winch, the simultaneous equations for tension, drive force, and payout rate may have no solution unless at least one of the damping or drag coefficients ($c_i$, $c_o$, $d_i$, $d_o$) is non-zero. Always provide some damping or drag when using zero inertia.

**Wire mass**: The winch wire is massless. If the mass of the real wire is significant, add it to the masses of the connected objects. The wire also has no hydrodynamic loading -- for applications where drag or added mass on the wire matters, model the wire as a Line instead.

**Stage limit**: The control mode remains fixed for each stage. Since OrcaFlex limits the number of stages, complex winch control sequences may hit the stage ceiling. Consider using external functions with whole-simulation control as an alternative for intricate payout schedules.

**Statics restrictions**: Non-zero rates of change of length or tension are not allowed in statics. Only specified length and specified tension modes are available.

**Frictionless pulleys at intermediate points**: The intermediate connection points model ideal pulleys -- no friction, no pulley inertia, perfect force transmission. If real pulley friction or efficiency matters, you must account for it outside the winch model (e.g., through applied forces or custom drive parameters).

## See Also

- [[orcaflex/entities/Line.md|Line]] -- the flexible line object that often serves as the winch wire in more detailed models
- [[orcaflex/entities/Vessel.md|Vessel]] -- common host for winch systems in offshore operations
- [[orcaflex/entities/6DBuoy.md|6D Buoy]] -- often deployed or recovered by winch
- [[orcaflex/entities/Link.md|Link]] -- simpler passive connection alternative (tether or spring/damper)
- [[orcaflex/source-summaries/Winchtheory.md|Winch theory]] -- drive-force algorithm, static and dynamic analysis equations
