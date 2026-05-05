---
title: "Turbine data: Tower"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Turbinedata,Tower.htm"
toc_path: "Modelling, data and results|Turbines|Turbine data"
source_hash: "a27cce7bed15c34d7a6842fe88a9f1ec2b9beafc.html"
topics: [turbines, tower, tower-influence, tower-shadow, velocity-deficit, potential-theory, tower-profile, drag-coefficient, turbulence-intensity, inflow]
entities_referenced: [Turbine, Tower]
concepts_referenced: [tower influence, tower shadow, potential theory, Bak model, Powles model, Eames model, velocity deficit, tower profile, drag coefficient, turbulence intensity, tower disturbance]
related_pages: ["Turbinedata.md", "Turbines.md", "Turbinetheory,Towerdisturbance.md", "Objectconnections.md"]
last_ingested: "2026-05-05"
---
# Turbine data: Tower

## Summary
This page covers the data for defining a wind turbine tower and parametrising the tower disturbance calculation that accounts for the tower's effect on turbine inflow. It describes the tower influence models (none, potential, or Bak) and tower shadow models (none, Powles, or Eames) for downwind rotors. Tower connection ends, position, and profile data (outer diameter, drag coefficient, and turbulence intensity) are also covered. The drag coefficient and turbulence intensity are only used for the disturbance calculation, not for aerodynamic loading on the tower itself.

## Key Content

Data to define the tower and parametrise the models used in the tower disturbance calculation.

### Tower influence

Used to account for the effect of the tower on the turbine inflow:

1. **None**: No tower influence model is active.
2. **Potential**: The classical potential theory model is applied.
3. **Bak**: Bak's model, incorporating a correction to the potential, is applied. Parametrised by the tower drag coefficient.

### Tower shadow

Used when modelling downwind rotors, to introduce an additional tower wake velocity deficit:

1. **None**: No tower shadow model is active.
2. **Powles**: A $\cos^2$ shaped velocity deficit model is applied. Parametrised by the tower drag coefficient.
3. **Eames**: A Gaussian shaped velocity deficit model is applied. Parametrised by both the tower drag coefficient and the tower turbulence intensity.

If tower influence and tower shadow are both **none**, the remaining data on the tower page do not apply, and the undisturbed wind field is used to calculate the turbine's aerodynamic loading.

### Tower connection

Each end of the tower can be **fixed**, **anchored** or connected to another object. The tower cannot be connected to the turbine.

### Position

Defines the position of the tower ends in terms of the connection coordinates $x$, $y$ and $z$.

### Tower profile data

These profiles are defined at a number of discrete unstretched arc lengths along the tower length, starting at end A. Data are assumed to vary linearly between the arc lengths at which they are given.

**Outer diameter**: The outer diameter of the tower.

**Drag coefficient**: The drag coefficient of the tower. Only available if the **Bak** tower influence model, or either tower shadow model, is selected.

**Note**: The tower drag coefficient is only used to parametrise the tower disturbance calculation. It is **not** used to calculate aerodynamic loading on the tower.

**Turbulence intensity**: The average turbulence inflow intensity. Only available if the **Eames** tower shadow model is selected, in which case a value greater than 0.05 must be specified.

**Note**: The turbulence intensity coefficient is only used to parametrise the tower disturbance calculation.

## Cross-References

- [[Turbinedata.md|Turbine data]] -- parent data form
- [[Turbines.md|Turbines]] -- tower definition
- [[Turbinetheory,Towerdisturbance.md|Theory: tower disturbance]] -- tower disturbance calculation details
- [[Objectconnections.md|Object connections]] -- connection coordinates
