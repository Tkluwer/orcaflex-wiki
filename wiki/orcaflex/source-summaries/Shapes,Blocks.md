---
title: "Shapes: Blocks"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Shapes,Blocks.htm"
toc_path: "Modelling, data and results|Shapes"
source_hash: "3c28d6d2342a84075c30886d68e6b4db9dc0cef8.html"
topics: [shapes, blocks, rectangular cuboid, geometry, orientation, connection axes]
entities_referenced: [Shape]
concepts_referenced: [block shape, shape axes, connection axes, orientation, size, rotation angles]
related_pages: [Shapes.md, Shapes,Data.md, Shapes,Drawing.md, Shapes,Cylinders.md, Shapes,Curvedplates.md, Shapes,Planes.md]
last_ingested: "2026-05-05"
---
# Shapes: Blocks

## Summary
A block shape is a rectangular cuboid defined by its size (extent in local axes) and orientation. One corner is at the shape origin (0,0,0) and the diagonally-opposite corner is given by the size vector. Orientation is specified by three successive rotation angles relative to the connection axes.

## Key Content

### Size
The block's extent in its local $\Sxyz$ axes. One corner of the block is at the origin, $(0,0,0)$; the diagonally-opposite corner is given by the $(x,y,z)$ components of **size**.

### Orientation
This consists of three rotation angles, rotation 1, 2 and 3, defining the block's orientation, $\Sxyz$, relative to the connection axes, $\Cxyz$. $\Sxyz$ is calculated by first aligning the block with $\Cxyz$, such that $\Sxyz = \Cxyz$. Rotation 1 is applied about $\vec{S}_x (=\vec{C}_x)$, followed by rotation 2 about the new $\vec{S}_y$ direction, and finally rotation 3 about the new (and final) $\vec{S}_z$ direction.

The remaining block data are common to all geometric shapes and are described under the shape data and drawing topics.

## Cross-References
- [[Shapes.md|Shapes]] -- overview of all shape types
- [[Shapes,Data.md|Shapes: Data]] -- common shape data (position, elastic solid properties, etc.)
- [[Shapes,Drawing.md|Shapes: Drawing]] -- drawing pens, wire frame, shaded drawing
- [[Shapes,Cylinders.md|Shapes: Cylinders]]
- [[Shapes,Curvedplates.md|Shapes: Curved plates]]
- [[Shapes,Planes.md|Shapes: Planes]]
