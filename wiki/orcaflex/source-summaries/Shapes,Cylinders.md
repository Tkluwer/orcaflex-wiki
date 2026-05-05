---
title: "Shapes: Cylinders"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Shapes,Cylinders.htm"
toc_path: "Modelling, data and results|Shapes"
source_hash: "4d4350146f2c8be2fb89ee1dfbefb6d5dbfa4647.html"
topics: [shapes, cylinders, hollow pipe, geometry, diameter, length, azimuth, declination, elastic solid, contact forces]
entities_referenced: [Shape]
concepts_referenced: [cylinder shape, inner diameter, outer diameter, length, azimuth, declination, connection axes, elastic solid, contact forces, wire frame facets, penetration model, reaction forces]
related_pages: [Shapes.md, Shapes,Data.md, Shapes,Drawing.md, Shapes,Curvedplates.md, Shapetheory.md, Directionconventions.md, Objectconnections.md]
last_ingested: "2026-05-05"
---
# Shapes: Cylinders

## Summary
A cylinder shape is a thick-walled hollow pipe defined by its inner and outer diameter, length, and axis direction (azimuth and declination). The number of facets used in drawing is controlled by the number of lines drawing parameter. For elastic solid cylinders, contact reaction forces are applied radially or axially depending on which surface is contacted.

## Key Content

### Definition
A cylinder shape is a thick-walled hollow pipe defined by its:
1. **Inner** and **outer diameter**
2. **Length**
3. **Azimuth** and **declination** of the axis

The azimuth and declination define the direction of the cylinder axis relative to the connection axes.

The remaining cylinder data are common to all geometric shapes and are described under the shape data and drawing topics.

### Drawing
Cylinders are drawn with circles representing the end faces and a number of rectangular facets around the curved surfaces. The number of facets used is the number of lines specified. Two gives a very simple wire frame profile of the cylinder, whilst a very large number gives a pseudo-opaque cylinder at the expense of drawing speed.

### Elastic Solid Contact Forces
If the cylinder is of the elastic solid type then, on contact with another object, reaction forces are applied:
1. Radially inwards if the object contacts the inner curved surface
2. Radially outwards if the object contacts the outer curved surface
3. Axially outwards if the object contacts one of the end faces

## Cross-References
- [[Shapes.md|Shapes]] -- overview of all shape types and elastic solid types
- [[Shapes,Data.md|Shapes: Data]] -- common shape data
- [[Shapes,Drawing.md|Shapes: Drawing]] -- drawing pens, wire frame, number of lines
- [[Shapes,Curvedplates.md|Shapes: Curved plates]] -- similar shape with variable radius
- [[Shapetheory.md|Shape theory]] -- penetration model for elastic solids
- [[Directionconventions.md|Direction conventions]] -- azimuth and declination definitions
- [[Objectconnections.md|Object connections]] -- connection axes
