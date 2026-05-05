---
title: "Shapes: Curved plates"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Shapes,Curvedplates.htm"
toc_path: "Modelling, data and results|Shapes"
source_hash: "3c49daa0c84af8e6a08fabd9b709fa189f506c7f.html"
topics: [shapes, curved plates, bellmouths, solid of revolution, hollow, profile, included angle]
entities_referenced: [Shape]
concepts_referenced: [curved plate shape, bellmouth, solid of revolution, hollow shape, variable radius profile, cubic Bessel interpolation, azimuth, declination, gamma, included angle of revolution]
related_pages: [Shapes.md, Shapes,Data.md, Shapes,Drawing.md, Shapes,Cylinders.md, Interpolationmethods.md]
last_ingested: "2026-05-05"
---
# Shapes: Curved plates

## Summary
Curved plate shapes are particularly suited to modelling bellmouths, though not restricted to this application. They are similar to cylinders as possibly hollow solids of revolution, but differ in that the radius may vary smoothly between the ends, and the angle of revolution may be less than 360 degrees. The varying profile uses cubic Bessel interpolation.

## Key Content

### Shape is Hollow
If ticked then the shape is hollow: it has both inner and outer surfaces, and its wall has a **thickness**.

### Orientation
This consists of three angles: **azimuth**, **declination** and **gamma**. The azimuth and declination of the principal axis define the shape's orientation relative to the connection axes. The gamma value defines the rotation of the shape about its own axis, so is only relevant when the **included angle of revolution** is less than 360 degrees.

### Included Angle of Revolution
The curved plate is a solid of revolution. A value of 360 degrees gives a complete revolution. Smaller values can be used to model partial or cut-away curved plates -- for example an included angle of 90 degrees.

### Thickness
If the **shape is hollow** then this value specifies the wall thickness, measured normal to the shape's principal axis.

**Note:** You may need to use an artificially large value for thickness in order to avoid objects passing through the wall of the shape during the statics calculation.

### Profile
The overall shape of the curved plate is given by a table of diameter, or radius (if you edit one, the other will be updated accordingly), against distance along the shape's principal axis or centreline. The radius is the radial distance (i.e. in direction normal to the shape axis) from the axis to the surface. If the shape is hollow then the profile defines the radius to the inner surface. If the shape is not hollow then the radius is that to the outer surface. Cubic Bessel interpolation is applied to generate a smooth profile.

The remaining curved plate data are common to all geometric shapes and are described under the shape data and drawing topics.

## Cross-References
- [[Shapes.md|Shapes]] -- overview of all shape types
- [[Shapes,Data.md|Shapes: Data]] -- common shape data
- [[Shapes,Drawing.md|Shapes: Drawing]] -- drawing pens, wire frame, shaded drawing
- [[Shapes,Cylinders.md|Shapes: Cylinders]] -- similar but constant radius
- [[Interpolationmethods.md|Interpolation methods]] -- cubic Bessel interpolation used for profile
