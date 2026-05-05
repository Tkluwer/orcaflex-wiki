---
title: "Shapes"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Shapes.htm"
toc_path: "Modelling, data and results|Shapes"
source_hash: "840465dfbca75765ec69f7f601f2cd45d76c2495.html"
topics: [shapes, modelling, elastic-solids, trapped-water, drawing, wire-frame, labels, geometric-shapes, contact, hydrodynamics]
entities_referenced: [Shape, Elastic solid, Trapped water, Drawing shape, Wire frame shape, Label shape]
concepts_referenced: [contact-forces, friction, hydrodynamic-shielding, moonpool, breakwater, bellmouth, surface-piercing, 3d-view, node-contact]
related_pages: []
last_ingested: "2026-05-05"
---
# Shapes

## Summary
Shapes are simple three-dimensional geometric objects in OrcaFlex that can be fixed in place or connected to other objects. Each shape has a **type** (elastic solid, trapped water, drawing, wire frame, or label) and a geometric **shape** (block, cylinder, curved plate, or plane). Elastic solids model physical barriers with specified stiffness that resist penetration and generate friction. Trapped water shapes model hydrodynamic shielding such as moonpools. Drawing and wire frame shapes are for visualisation only. Label shapes display arbitrary text in the 3D view.

## Key Content

### Overview
Shapes are simple three-dimensional geometric objects that may be [fixed in place or connected to other objects](Shapes,Data.htm#SolidConnection). Each has a specific **type**:

1. **Elastic solids** are used to model physical obstacles
2. **Trapped water** shapes are used to model moonpools or other areas where fluid motion is suppressed
3. **Drawing** and **wire frame** shapes have no physical effect on the model and are intended for drawing purposes only
4. **Labels** have no physical effect, but define arbitrary text to be drawn on the [3D view](3Dviews.htm)

Elastic solids, trapped water and drawing shapes have a specific geometric **shape**, one of [block](Shapes,Blocks.htm), [cylinder](Shapes,Cylinders.htm), [curved plate](Shapes,Curvedplates.htm), and [plane](Shapes,Planes.htm).

These two fundamental properties, **type** and **shape**, may be combined (with the exception of labels and wire frame, which are shapeless) to represent a variety of objects. For example, an elastic solid with a curved plate shape can be used to model a bellmouth, or a cylindrical trapped water shape can represent a moonpool.

### Diagram
A figure shows examples of block, cylinder and curved plate shapes.

## Shape types

### Elastic solids
An elastic solid represents a physical barrier to [lines](Lines.htm), [3D buoys](3Dbuoys.htm), and [6D buoys](6Dbuoys.htm); it has no effect at all on other objects. It is made of a material of a [specified stiffness](Shapes,Data.htm#SolidStiffness) which, when contact occurs, resists penetration and, through [friction coefficients](Frictioncoefficientsdata.htm), generates friction. Full details of these calculations are given under the [shape theory](Shapetheory.htm#ElasticSolids) topic.

Note, however, that elastic solids are intended only for modelling the overall limitation on movement that a physical barrier presents; they are not designed to model an object's interaction with the barrier in detail. The calculations of, for example, the contact area and penetration depth are simplistic, and do not allow for the detailed geometric shape of the object.

Lines only interact with elastic solids through their nodes, so it is possible for an elastic solid smaller than the [line segment length](Linedata,Structure.htm#LineStructureSegmentation) to fall between adjacent nodes without making contact -- the line appears to simply pass through the solid unhindered. The line segment length should therefore be small compared to the dimensions of any elastic solid with which the line may make contact.

### Trapped water
Trapped water can be used to model hydrodynamic shielding, such as inside a spar, where wave and current effects are suppressed.

Inside a trapped water shape, the fluid motion is calculated as if the fluid were moving with the shape. So if the trapped water shape is **fixed**, then no fluid motion occurs in the shape -- representing a breakwater, for instance. But if the shape is connected to a moving vessel, say, then the trapped water moves with the vessel -- this effect could be used to model a moonpool.

| | |
|---|---|
| **Notes:** | Objects are not affected by any trapped water shapes which are connected to themselves. If they were, this would set up an undesirable feedback loop (consider a buoy, part of which is in trapped water: the buoy motion determines the position of the shape, but the shape affects the buoy motion...). If a trapped water shape is attached to a line, the single line node where the attachment is made cannot be shielded by the trapped water, but the rest of the nodes in that line will be shielded when they are within the shape. |
| | If a [trapped water shape is surface-piercing](Shapetheory.htm#TrappedWater), the wave surface appears within the shape unaltered. |

### Drawing and wire frame shapes
[Drawing](Shapes,Drawing.htm) and [wire frame](Shapes,Wireframe.htm) shapes have no physical effect on the model. They can be used to draw objects of interest and do not interact with other objects.

### Label shapes
[Label shapes](Shapes,Labels.htm) have no physical effect on the model, and the geometric shape is suppressed. They are used to draw arbitrary text labels on the [3D view](3Dviews.htm).

| | |
|---|---|
| **Note:** | *Label shapes* is something of a misnomer since they have no shape. Whilst this is potentially confusing, we took the decision to include this functionality in the shape object because it is the object most commonly used purely for visualisation. |

## Cross-References
- [Shapes,Data.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/Shapes,Data.htm) -- Shapes data form (connection, stiffness)
- [Shapes,Blocks.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/Shapes,Blocks.htm) -- Block shapes
- [Shapes,Cylinders.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/Shapes,Cylinders.htm) -- Cylinder shapes
- [Shapes,Curvedplates.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/Shapes,Curvedplates.htm) -- Curved plate shapes
- [Shapes,Planes.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/Shapes,Planes.htm) -- Plane shapes
- [Shapes,Drawing.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/Shapes,Drawing.htm) -- Drawing shapes
- [Shapes,Wireframe.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/Shapes,Wireframe.htm) -- Wire frame shapes
- [Shapes,Labels.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/Shapes,Labels.htm) -- Label shapes
- [Lines.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/Lines.htm) -- Lines (interact with elastic solids)
- [3Dbuoys.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/3Dbuoys.htm) -- 3D buoys (interact with elastic solids)
- [6Dbuoys.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/6Dbuoys.htm) -- 6D buoys (interact with elastic solids)
- [Shapetheory.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/Shapetheory.htm) -- Shape theory (elastic solids, trapped water)
- [Frictioncoefficientsdata.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/Frictioncoefficientsdata.htm) -- Friction coefficients
- [Linedata,Structure.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linedata,Structure.htm) -- Line segmentation
- [3Dviews.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/3Dviews.htm) -- 3D views
