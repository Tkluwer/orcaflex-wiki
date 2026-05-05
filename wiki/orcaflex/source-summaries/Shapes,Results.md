---
title: "Shapes: Results"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Shapes,Results.htm"
toc_path: "Modelling, data and results|Shapes"
source_hash: "dea7048aca86de143d1e7bfb3578a411048adba3.html"
topics: [shapes, results, contact force, position, velocity, acceleration, rotation, elastic solids]
entities_referenced: [Shape]
concepts_referenced: [contact force, global coordinates, local axes, dynamic position, rotation angles, velocity, acceleration, range jump suppression, elastic solids]
related_pages: [Shapes.md, Results,Producingresults.md, Shapes,Data.md, Coordinatesystems.md]
last_ingested: "2026-05-05"
---
# Shapes: Results

## Summary
Lists all result variables available for shapes. For elastic solids, contact force results are available (magnitude and components in both global and local axes). All shapes report position (X, Y, Z), dynamic position, rotation (three successive angles), dynamic rotation, velocity, and acceleration.

## Key Content

For general information on selecting and producing results, see the producing results topic.

### Contact Force Results (Elastic Solids Only)

**Contact force, contact GX force, contact GY force, contact GZ force, contact Lx force, contact Ly force, contact Lz force**

Available only for elastic solids, these are the magnitude and components of the total force applied by the elastic solid to other objects in the model. The components are reported with respect to both global axes $(G\urm{X}, G\urm{Y}, G\urm{Z})$ and local axes $(L\urm{x}, L\urm{y}, L\urm{z})$.

### Position Results

**X, Y, Z**

The global coordinates of the shape origin.

**Dynamic x, dynamic y, dynamic z**

The position of the shape, relative to its static position and with respect to its static orientation. By static position and static orientation we mean the position and orientation in the model's static state. So, if $P\urm{inst}$ is the instantaneous position, and $P\urm{static}$ the static position, then these results report $P\urm{inst} - P\urm{static}$ with respect to the shape's static axis directions.

### Rotation Results

**Rotation 1, rotation 2, rotation 3**

The orientation of the shape relative to global axes. These are three successive rotations that take the global axes directions $\GXYZ$ to the shape axes directions $\Sxyz$, applied as follows. First align the shape with global axes, so that $\Sxyz$ are in the same directions as $\GXYZ$. Then apply rotation 1 about $\vec{S}_x (=\vec{G}_X)$, followed by rotation 2 about the new $\vec{S}_y$ direction, and finally rotation 3 about the new (and final) $\vec{S}_z$ direction.

Rotation 2 is in the range -90 degrees to +90 degrees. Range jump suppression is applied to rotation 1 and rotation 3, so values outside the range -360 degrees to +360 degrees might be reported.

**Dynamic Rx, dynamic Ry, dynamic Rz**

These angles define the orientation of the shape relative to its static orientation. Considered as a vector, $\vec{R} = (R\urm{x}, R\urm{y}, R\urm{z})$ defines the rotation from the static orientation to the instantaneous orientation. The rotation is about the direction of $\vec{R}$, and has magnitude $|\vec{R}|$.

### Velocity and Acceleration

**Velocity, GX velocity, GY velocity, GZ velocity, Acceleration, GX acceleration, GY acceleration, GZ acceleration**

The magnitude and components (with respect to global axes) of the velocity and acceleration of the shape origin.

## Cross-References
- [[Shapes.md|Shapes]] -- overview of all shape types and elastic solids
- [[Results,Producingresults.md|Producing results]] -- general results workflow
- [[Shapes,Data.md|Shapes: Data]] -- shape data including position
- [[Coordinatesystems.md|Coordinate systems]] -- global axes $\GXYZ$
