---
title: "Link"
product: "OrcaFlex"
type: entity
category: "object"
topics: [link, tether, spring-damper, spring, damper, connection, stiffness, damping, tension-only, piecewise-linear]
source_pages:
  - "orcaflex/source-summaries/Links.md"
  - "orcaflex/source-summaries/Links,Data.md"
  - "orcaflex/source-summaries/Links,Results.md"
related_entities:
  - "orcaflex/entities/Line.md"
  - "orcaflex/entities/Vessel.md"
  - "orcaflex/entities/6DBuoy.md"
  - "orcaflex/entities/Winch.md"
related_concepts: []
---
# Link

## Overview

A Link in OrcaFlex is a simple spring, damper, or combined spring-damper connection that joins two points in the model and applies equal and opposite forces to them. Links are the simplest form of mechanical connection in OrcaFlex: they have no mass, no hydrodynamic loading, and no bending stiffness. They exist purely to apply a force between two points based on their relative displacement and (for dampers) their relative velocity.

Two link types are available:

- **Tether**: A simple elastic tie that carries tension only. When the distance between its ends is less than the unstretched length, the tether goes slack and applies zero force. Tethers have linear stiffness and no damping.
- **Spring/damper**: A combined spring and independent damper unit. Unlike tethers, spring/dampers can carry both compression and tension. Both the spring and the damper components can independently be set to **linear** or **piecewise-linear** force characteristics, allowing representation of complex, non-ideal mechanical behaviour.

Links are attractive because they are computationally cheap and easy to set up. They are the right choice when the mass and hydrodynamic effects of the physical connector are negligible, and when you do not need the full bending stiffness, seabed contact, or distributed loading that a Line provides.

## Purpose and Typical Use

Links are used when a simplified connection suffices:

- **Tethers between buoys and anchors**: A taut mooring where the line mass is negligible can be modelled as a tether, capturing tension-only stiffness with zero force under slack conditions.
- **Wires and cables where mass is small**: Lightweight instrument wires, guide wires, or trigger lines whose mass and drag do not materially affect system dynamics.
- **Mechanical stops and gap elements**: A spring/damper with piecewise-linear stiffness can model a gap-contact element: zero stiffness over a gap, high stiffness when contact is made. This can represent fender contact, bumper stops, or motion limiters.
- **Simplified lift lines**: A spring/damper connecting a vessel to a subsea payload, where the detailed dynamics of the wire (vortex-induced vibration, bending, distributed drag) are not of interest.
- **Damper-only connections**: Setting the spring component to zero stiffness and specifying a linear or piecewise-linear damper yields a pure viscous connection, useful for modelling energy dissipation devices.
- **Negative stiffness or damping**: Because piecewise-linear tables accept arbitrary values, links can represent active elements -- though users must understand the implications of negative stiffness or damping on simulation stability.

Links complement the Line object: if you need bending stiffness, distributed hydrodynamic loads, seabed contact, or torsional effects, use a Line. If you need only the end-to-end axial force relationship, a Link is simpler and faster. Links also serve as a lightweight alternative to a Winch when only a passive force element is required, without active payout or tension control.

## Key Properties

### Common Data

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Name | text | Used to refer to the link | Yes | -- |
| Type | tether / spring/damper | Link type (see descriptions below) | Yes | tether |
| Connection A | connection ref | Object and position for first end; can be fixed, anchored, or connected | Yes | -- |
| Connection B | connection ref | Object and position for second end; can be fixed, anchored, or connected | Yes | -- |
| Release at start of stage | integer or '~' | Stage number at which the link releases and applies no further forces | No | '~' |

### Tethers

Tethers are the simplest link type. They carry tension only (go slack under compression) with linear stiffness and no damping.

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Unstretched Length ($l_0$) | positive real | Length below which the tether goes slack | Yes | -- |
| Stiffness ($k$) | positive real | Tension = $k(l-l_0)/l_0$ for $l > l_0$; zero otherwise | Yes | -- |

The tether tension is:

$$T = \begin{cases} \dfrac{k(l-l_0)}{l_0} &\text{for } l > l_0 \\ 0 &\text{for } l \leq l_0 \end{cases}$$

where $l$ is the instantaneous stretched length (distance between the two ends).

### Spring/dampers: Spring Component

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Stiffness type | linear / piecewise-linear | Whether the spring has a linear or tabulated force-length relationship | Yes | linear |
| Unstretched length ($l_0$) | positive real | Length at which the spring produces zero tension (linear spring only) | Yes (linear) | -- |
| Stiffness ($k$) | positive real | Linear spring constant; $T = k(l-l_0)$ | Yes (linear) | -- |
| Force-length table | table (length, tension) | Piecewise-linear spring characteristic; negative tension = compression | Yes (non-linear) | -- |

For a **linear** spring, tension is:

$$T = k(l-l_0)$$

Unlike tethers, the spring/damper does _not_ go slack when $l < l_0$; it enters compression, indicated by a negative $T$. **The stiffness units differ from tethers**: for a spring/damper the stiffness is $k$ in force per length, while for a tether it is $k/l_0$ (a normalised stiffness).

For a **piecewise-linear** spring, the force characteristic is specified as a table of tension vs. length. OrcaFlex interpolates linearly between tabulated values and extrapolates linearly for lengths outside the table range.

### Spring/dampers: Damper Component

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Damping type | linear / piecewise-linear / none | Whether the damper has a linear or tabulated force-velocity relationship | Yes | none |
| Damping ($c$) | real | Linear damping coefficient; additional tension = $c\,\dot{l}$ | Yes (linear) | -- |
| Force-velocity table | table (velocity, tension) | Piecewise-linear damper characteristic | Yes (non-linear) | -- |

For a **linear** damper, the additional tension is $c\,\dot{l}$, where $\dot{l}$ is the rate of change of the stretched length.

For a **piecewise-linear** damper, the force characteristic is a table of tension vs. velocity. For a passive damper, the tension should normally have the same sign as the velocity (otherwise negative damping will be applied). Interpolation and extrapolation follow the same linear rules as the spring.

### Available Results

| Result | Description |
|--------|-------------|
| Tension | Total tension in the link (spring + damper contributions) |
| Length | Instantaneous stretched length between the two ends |
| Velocity | Rate of increase of the stretched length |
| Azimuth, Declination | Orientation angles of the end A to end B direction, relative to global axes |
| End A X, Y, Z | Global coordinates of end A |
| End B X, Y, Z | Global coordinates of end B |

## Relationships

- **Line**: Lines and links both connect two points and transmit axial force, but lines have mass, hydrodynamic properties, bending stiffness, and seabed interaction. A link is the simplified, massless alternative when these effects are negligible.
- **Vessel**: Links commonly connect vessels to anchors, buoys, or subsea equipment. A tether from a vessel to an anchor is a classic use case.
- **6D Buoy**: Links can connect 6D buoys to each other, to vessels, or to anchors, forming simple mooring or interconnection systems.
- **Winch**: A winch provides active control over line length (payout/haul-in) with a drive system model. A link provides only passive force response. When payload deployment must be actively controlled, use a winch; when only the elastic connection matters, use a link.
- **Object connections**: Links use the same connection system as all OrcaFlex objects. Either end can be fixed, anchored, or connected to any other model object with coordinate offsets.

## Gotchas and Notes

**Stiffness units differ between tethers and spring/dampers**: This is a common pitfall. For a tether, the tension formula is $T = k(l-l_0)/l_0$, meaning $k$ has units of force. For a linear spring/damper, the formula is $T = k(l-l_0)$, so $k$ has units of force per length. If you copy a stiffness value from a tether to a spring/damper or vice versa, the result will be wrong. Always confirm which link type you are using before entering stiffness data.

**No mass, no hydrodynamics**: Links are purely force elements. The mass of any real wire or rope being represented must be accounted for by increasing the masses of the connected objects. If the distributed mass and drag of the connector are significant, a Line object is the correct choice.

**Tether goes slack silently**: When a tether goes slack (distance between ends $\leq$ unstretched length $l_0$), the tension becomes exactly zero. There is no snap-load model, no contact stiffness upon re-engagement -- the tether simply stops applying force. If the slack-snap transition matters (e.g., in mooring shock load analysis), a Line with appropriate compression behaviour may be more suitable.

**Piecewise-linear extrapolation**: For both springs and dampers, values outside the range of the specified table are obtained by linear extrapolation. This can produce unintended forces if the system moves beyond the expected operating range. Always ensure your table covers the full range of lengths or velocities the system may experience, or verify that the extrapolated behaviour is physically reasonable.

**Negative damping**: The piecewise-linear damper table allows entries where tension has the opposite sign from velocity (negative damping). This adds energy to the system and can drive instability. Negative damping may be intentional (representing an active or powered device) or accidental (data entry error). Review damper tables carefully.

**Single axial degree of freedom**: Links apply force only along the line between their two connection points. They provide no transverse stiffness, no bending resistance, and no torsion. If the connected objects can move in directions that a real connector would resist, the link will not capture that resistance.

**Release at stage**: Once released, a link applies zero force indefinitely -- it does not re-engage in later stages. If you need re-engagement behaviour, consider using a piecewise-linear spring with a large gap, or modelling the connection as a Winch with stage-dependent control.

**Compression behaviour differs**: Tethers go slack and apply zero force under compression. Spring/dampers carry compression with the sign of the tension becoming negative. These are fundamentally different behaviours -- choose based on whether the physical connector can support compression.

## See Also

- [[orcaflex/entities/Line.md|Line]] -- full flexible line with mass, hydrodynamics, and bending stiffness
- [[orcaflex/entities/Winch.md|Winch]] -- active payout/haul-in mechanism for controlled line deployment
- [[orcaflex/entities/Vessel.md|Vessel]] -- common host object for link connections
- [[orcaflex/entities/6DBuoy.md|6D Buoy]] -- often interconnected or tethered by links
- [[orcaflex/source-summaries/Links,Data.md|Links: Data]] -- complete data form reference with equations
