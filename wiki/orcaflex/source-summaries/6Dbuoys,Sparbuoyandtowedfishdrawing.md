---
title: "6D buoys: Spar buoy and towed fish drawing"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/6Dbuoys,Sparbuoyandtowedfishdrawing.htm"
toc_path: "Modelling, data and results|6D buoys"
source_hash: "6ca906e5e263f39a3cde523516a49563ba85adf1.html"
topics: [6d-buoys, spar-buoys, towed-fish, drawing, wire-frame, cylinders, contact-forces, seabed]
entities_referenced: [Spar Buoy, Towed Fish, 6D Buoy]
concepts_referenced: [wire frame drawing, square cylinders, circular cylinders, cylinder geometry, contact forces, seabed interaction, shape interaction]
related_pages: ["6Dbuoys.md", "6Dbuoys,Sparbuoyandtowedfishproperties.md", "6Dbuoytheory,Contactforces.md"]
last_ingested: "2026-05-05"
---
# 6D buoys: Spar buoy and towed fish drawing

## Summary
This page describes the two wire frame drawing methods for spar buoys and towed fish: drawing as square-based cuboids or as circular cylinders. The choice is purely visual and does not affect calculations. However, square cylinder vertices correspond to those used for contact force calculations with the seabed or shapes, even when circular drawing is selected, so square cylinder drawing can help understand contact behaviour.

## Key Content

Spar buoys and towed fish may be drawn in one of two ways in a wire frame 3D view:

**Draw square cylinders**: Each cylinder is drawn as a square-based cuboid. OrcaFlex automatically generates the vertices and edges. There are eight vertices per cylinder and the square base has a side length equal to the outer diameter of the actual circular cylinder. Hollow cylinders do not have their bore depicted.

**Draw circular cylinders**: The circular cylinders are drawn as such, with separate pens for the outside and inside of the cylinders. An editable number of lines are drawn in the axial direction to represent the cylinder surface; increasing this number makes the drawing more realistic but increases drawing time.

The buoy calculations are entirely independent of the choice of cylinder drawing method. In general, circular cylinders give a more natural presentation. The vertices of the square cylinders, however, correspond to those used for calculation of any contact with the seabed or shapes (even if circular cylinders are drawn); drawing square cylinders can, therefore, be helpful in understanding the buoy behaviour in these circumstances.

## Cross-References

- [[6Dbuoys.md|6D buoys]] -- parent entity
- [[6Dbuoys,Sparbuoyandtowedfishproperties.md|Spar buoy and towed fish properties]] -- cylinder geometry and outer diameter
- [[6Dbuoytheory,Contactforces.md|Contact forces theory]] -- seabed and shape contact calculations
