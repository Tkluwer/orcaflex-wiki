---
title: "Vessel data: Prescribed motion"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseldata,Prescribedmotion.htm"
toc_path: "Modelling, data and results|Vessels|Vessel data"
source_hash: "pages/0187e3ba25ca997071cfbb7fb83b82cea2d1bab2.html"
topics: ["vessel", "prescribed motion", "primary motion", "speed", "direction", "rate of turn", "azimuth", "heading"]
entities_referenced: ["Vessel"]
concepts_referenced: ["prescribed motion", "primary motion", "simulation stages", "azimuth", "vessel heading", "velocity discontinuities", "rate of turn"]
related_pages: ["Vesseldata.md", "Vesseldata,Calculationdata.md", "Generaldata,Analysis.md", "Directionconventions.md"]
last_ingested: "2026-05-05"
---
# Vessel data: Prescribed motion

## Summary
This page describes the prescribed motion data, applicable when a vessel's primary motion is set to **prescribed**. It enables the user to drive the vessel along a predetermined path by specifying the velocity (speed and direction) and rate of change of heading for each simulation stage. Speed can be given as constant or as a speed change (acceleration), and direction can be relative to global X or vessel heading. A warning is issued if the data produces velocity discontinuities at stage boundaries.

## Key Content

### Overview
The prescribed motion data only apply if the vessel's primary motion is **prescribed**. It enables you to *drive* the vessel around the sea surface along a predetermined path, by specifying how the vessel's primary position and heading change during the simulation.

The vessel is driven by defining, for each stage of the simulation, the velocity (speed and direction) of the primary position and the rate of change of the heading.

**Warning:** Prescribed motion can cause discontinuities of velocity at stage boundaries, and these may cause transients in the system. OrcaFlex issues a warning at the start of the simulation if the data will result in a discontinuous vessel velocity.

### Speed of motion
For each simulation stage, the speed of the motion can be given either directly as a **constant speed** or indirectly as **speed change**.

A constant speed applies throughout the stage.

Speed change is the amount by which speed is incremented (or decremented) during the stage. For example, a speed change of 1m/s over a stage of length 10 seconds causes a uniform acceleration of 0.1m/s^2 to be applied throughout the stage, so that if the vessel starts at rest then at the end of the stage the vessel is travelling at 1m/s.

**Note:** Negative speeds may be given.

### Direction of motion
For each stage the direction of the motion can be given, either relative to the **global X** direction or relative to **vessel heading**.

The direction value is interpreted as an azimuth. So a value of 90 degrees relative to global $X$ direction, for instance, would result in the motion being in the global $Y$ direction. And if the vessel's heading was 130 degrees and the direction of motion was 50 degrees relative to the vessel heading, then the motion would be an azimuth of 130 degrees + 50 degrees = 180 degrees relative to global, that is in the global $-X$ direction.

**Note:** The direction of motion is not restricted to be in the same direction as the vessel heading.

### Rate of turn
In addition to varying the velocity of the primary position, you can define a **rate of turn** for each stage. This is the angle change per second to be applied to the vessel's heading throughout the stage.

If the direction of motion is specified relative to the vessel heading and the rate of turn is non-zero, then the vessel velocity direction will vary during the stage. In addition, if the direction is 0 degrees relative to vessel heading, then the vessel velocity, whilst varying, will be always in the vessel heading direction.

If the direction is specified relative to the global $X$ direction, then the vessel velocity direction is not affected by the rate of turn.

## Cross-References
- [[Vesseldata.md|Vessel data]] — main vessel data form
- [[Vesseldata,Calculationdata.md|Calculation data]] — primary motion settings
- [Generaldata,Analysis.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/Generaldata,Analysis.htm) — simulation stages
- [Directionconventions.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/Directionconventions.htm) — azimuth direction convention
