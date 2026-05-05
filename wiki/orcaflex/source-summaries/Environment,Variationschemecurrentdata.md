---
title: "Environment: Variation scheme current data"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Environment,Variationschemecurrentdata.htm"
toc_path: "Modelling, data and results|Environment"
source_hash: "4c25dd0db54ad8b39b20e24032c74535a83eed92.html"
topics: [environment, current data, variation scheme, horizontal current variation, vertical current variation, interpolated method, power law method, reference current, current profile, current rotation]
entities_referenced: ["Environment"]
concepts_referenced: ["variation scheme current", "horizontal current variation", "vertical current variation", "interpolated method", "power law method", "reference current", "current profile", "current rotation", "vertical stretching", "current speed and direction", "current exponent"]
related_pages: ["Environment,Currentdata.md", "Currenttheory.md", "Environment,Tabularcurrentdata.md"]
last_ingested: "2026-05-05"
---
# Environment: Variation scheme current data

## Summary
This page documents the variation scheme current model in OrcaFlex, which defines current velocity through separate horizontal and vertical schema. It covers the horizontal variation factor, the two vertical variation methods (interpolated profile and power law), reference current definitions, the current profile table with rotation interpolation, and the vertical profile visualisation tools. Current acceleration is always zero under this model.

## Key Content

The variation scheme allows current velocity to be set based on separate horizontal and vertical schema.

> **Note:** The current acceleration is assumed to always be zero in the variation scheme -- even when current ramping or time-varying speed and direction are in use. Non-zero accelerations can be specified using the tabular current model.

### Horizontal current variation
Current speed is allowed to vary with horizontal position. The variation is given as a dimensionless multiplicative factor. If it is used in conjunction with variation of current speed with depth, the factor will be applied at all depths.

A value of '~' means that there is no horizontal current variation. A numeric value (e.g. 0.5) allows you to apply a scaling factor to the vertical current speed profile.

To model current speed variation with horizontal position you must define a horizontal variation factor variable data source. The horizontal variation factor is assumed to be constant in the direction normal to the given axis.

Negative factors can be used which allow you to model reversing currents.

### Vertical current variation

#### Current method
Can be interpolated or power law. The interpolated method uses a full depth profile with variable speed and direction. The power law method uses an exponential decay formula.

### Data for interpolated method

#### Speed and direction
The magnitude and direction of a reference current (generally taken as the surface current). The actual current at a given Z level is then defined relative to this reference current by a current profile.

The direction is the direction in which the current is progressing -- for example, 0 degrees and 90 degrees mean currents flowing in the $X$ and $Y$ directions, respectively.

The speed and direction can be fixed, vary with simulation time or be given by an external function.

#### Profile
A current profile is defined by specifying multiplicative factors and rotations at various depths, relative to the reference current. At each **depth** in the table the current speed is the reference current speed multiplied by the **factor** for that depth; the direction is the reference direction plus the **rotation** specified. Current speed and direction are interpolated linearly between the given depths. The current at the greatest depth given is applied to any depth below this. Similarly, the current at the least depth given is applied to any depth above this.

Negative factors may be used to model reversing currents.

> **Note:** OrcaFlex interpolates rotations over the shortest route. For example if consecutive rows in the table specify rotations of 350 degrees and 10 degrees then OrcaFlex interpolates passing through 355 degrees, 0 degrees and 5 degrees.

If you prefer to enter current speeds and directions directly, rather than using a reference current and reference-relative profile, simply set the reference current speed to 1 and the reference direction to 0.

### Data for power law method

#### Speed at surface and at seabed
The current speed at the still water level and at the seabed. These limiting values are applied at all horizontal positions, with exponential decay between these limits as described by the theory. As a result, vertical stretching is always applied for power law currents.

> **Note:** The current speed at the seabed cannot be greater than that at the surface.

#### Direction
The current direction is the same at all levels. The direction specified is that in which the current is progressing -- for example, 0 degrees and 90 degrees mean currents flowing in the $X$ and $Y$ directions, respectively.

#### Exponent
This determines how the current decays. With a smaller value, the decay is spread more evenly across the water depth. With a higher value, the decay mostly occurs close to the seabed.

### View vertical profile graph, view vertical profile 3D view
The vertical profile graph plots Z against current speed, which can be useful to help visualise and check your vertical current speed variation.

The vertical profile 3D view displays a 3D view with a number of arrows showing the current velocity vectors at a range of depths. These vectors are non-dimensionalised: they do not show absolute current speeds, but they enable comparison of current speeds at varying depths. This view is particularly useful for visualising and checking current profile rotation data.

> **Note:** The vertical profile graph and 3D view can only be drawn if the current speed and direction have fixed values (i.e. they are not variable data items).

## Cross-References
- [[Environment,Currentdata.md|Environment: Current data]] -- current ramping
- [[Currenttheory.md|Current theory]] -- power law method, vertical stretching
- [[Environment,Tabularcurrentdata.md|Environment: Tabular current data]] -- tabular current model (alternative with non-zero acceleration)

The following pages are referenced from this source but have not yet been ingested:
- Variabledata.htm (horizontal variation factor variable data)
- Dynamicanalysis.htm (simulation time)
- Externalfunctions.htm (external function variable data)
- Directionconventions.htm (direction conventions)
