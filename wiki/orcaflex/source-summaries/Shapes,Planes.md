---
title: "Shapes: Planes"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Shapes,Planes.htm"
toc_path: "Modelling, data and results|Shapes"
source_hash: "6ecc17540d98a1ba6aa1cb12b624f9cfb61459cc.html"
topics: [shapes, planes, infinite surface, slope angle, slope direction, connection axes, inside/outside]
entities_referenced: [Shape]
concepts_referenced: [plane shape, infinite plane, slope angle, slope direction, inside surface, connection axes, coordinate systems]
related_pages: [Shapes.md, Shapes,Data.md, Shapes,Drawing.md, Coordinatesystems.md, Objectconnections.md, Directionconventions.md]
last_ingested: "2026-05-05"
---
# Shapes: Planes

## Summary
A plane shape is an infinite plane surface, defined by a point on the plane and the maximum slope angle and direction. The slope angle and direction are relative to the xy-plane of the connection axes. The "inside" of the plane is on the negative z side if the slope angle is between -90 and +90 degrees, and on the positive z side otherwise.

## Key Content

### Definition
A plane shape is an infinite plane surface, defined by specifying a point on the plane and the maximum slope angle and direction of the plane.

### Slope Angle, Slope Direction
The slope angle is the angle of elevation of the line of maximum slope, relative to the $xy$-plane of the connection axes; the slope direction is the direction of the line of maximum upwards slope, again relative to the $xy$-plane of the connection axes. For example, if the plane were **fixed** relative to the global coordinate system, then a slope angle of 0 degrees would represent a horizontal plane, whereas a slope angle 90 degrees would represent a vertical plane. Similarly, a slope angle of 30 degrees and a slope direction of 90 degrees indicate that the plane slopes upwards in the positive $y$-direction at 30 degrees to the $xy$-plane of the connection axes.

The *inside* of a plane is on the negative $z$ side (i.e. below, for a fixed or anchored plane) if the slope angle is in the range -90 degrees to +90 degrees, and on the positive $z$ side (i.e. above for a fixed or anchored plane) otherwise.

The remaining plane data, including its position, are common to all geometric shapes and are described under the shape data and drawing topics.

## Cross-References
- [[Shapes.md|Shapes]] -- overview of all shape types
- [[Shapes,Data.md|Shapes: Data]] -- common shape data including position
- [[Shapes,Drawing.md|Shapes: Drawing]] -- wire frame grid density and shaded plane translucency
- [[Coordinatesystems.md|Coordinate systems]] -- global coordinate system
- [[Objectconnections.md|Object connections]] -- connection axes
- [[Directionconventions.md|Direction conventions]] -- direction conventions
