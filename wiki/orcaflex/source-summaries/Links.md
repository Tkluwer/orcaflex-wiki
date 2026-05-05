---
title: "Links"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Links.htm"
toc_path: "Modelling, data and results|Links"
source_hash: "269735429e3fb689159182d20d6b636e9ee129c3.html"
topics: [links, modelling, tethers, spring-dampers, tension, compression, stiffness, damping]
entities_referenced: [Link, Tether, Spring/damper]
concepts_referenced: [spring-connection, tension-only, linear-stiffness, piecewise-linear-stiffness, damper]
related_pages: []
last_ingested: "2026-05-05"
---
# Links

## Summary
Links are simple spring or spring-damper connections in OrcaFlex that link two points in the model. They have no mass or hydrodynamic loading and apply equal and opposite forces to their two connection points. Two types are available: **tethers** are simple elastic ties that carry tension only (going slack under compression), while **spring/dampers** can carry both compression and tension, with either linear or piecewise-linear force relationships for both the spring and independent damper components. Links are useful for modelling items such as wires where mass and hydrodynamic effects are negligible.

## Key Content

### Overview
**Links** are simple spring or spring-damper connections linking two points in the model, for example a node on a line to a vessel, or a buoy to an anchor. They pull the two points together, or hold them apart, with a force that depends on their relative positions and velocities.

Links have no mass or hydrodynamic loading and simply apply an equal and opposite force to the two points. They are useful for modelling items such as wires where the mass and hydrodynamic effects are small and can be neglected.

Two types of link are available:

**Tethers** are simple elastic ties that can take tension but not compression. The unstretched length and stiffness of the tether are specified. If the distance between the ends is less than the unstretched length, the tether falls slack and does not apply a force.

**Spring/dampers** are combined spring and independent damper units. The spring can take both compression and tension, and may have either a linear or a piecewise-linear length-force relationship. The damper velocity-force relationship may likewise be linear or piecewise-linear.

### Diagram
A figure illustrates the two link types: tether and spring/damper.

## Cross-References
- [Links,Data.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/Links,Data.htm) -- Links data form
