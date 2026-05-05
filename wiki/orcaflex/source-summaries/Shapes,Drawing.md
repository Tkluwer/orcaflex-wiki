---
title: "Shapes: Drawing"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Shapes,Drawing.htm"
toc_path: "Modelling, data and results|Shapes"
source_hash: "a9b3967533f8fcd31909e62703134df01e664b4d.html"
topics: [shapes, drawing, wire frame, shaded drawing, 3D models, imported meshes, panel mesh, pens, translucency]
entities_referenced: [Shape, 6D Buoy, Vessel]
concepts_referenced: [wire frame drawing, shaded drawing, 3D model import, panel mesh, DirectX .x, Wavefront .obj, Wamit .gdf, culling, mirror plane, coordinate convention, translucency, draw size, body number, dry panels]
related_pages: [Shapes.md, Shapes,Wireframe.md, Shapes,Planes.md, Shapes,Labels.md, Shadedgraphics.md, Importing3Dmodels.md, Relativepaths.md, Importingwireframedrawingdata.md]
last_ingested: "2026-05-05"
---
# Shapes: Drawing

## Summary
Describes how shapes are drawn in both wire frame and shaded 3D views. Wire frame drawing uses pens for inside/outside surfaces and configurable number of lines. Shaded drawing supports imported 3D models in multiple formats (.x, .obj, GDF, FDF, CSF, Aqwa .dat, Hydrostar .hst, Sesam .fem, Nemoh .dat, Gmsh .msh) with options for scaling, culling, mirroring, symmetry, and plane translucency.

## Key Content

### Wire Frame Drawing

#### Pens and Number of Lines
Each surface of a shape is drawn as a wire frame using one of the specified pens. To aid visualisation, the **outside pen** is used if the surface is being viewed from the outside of the shape, and the **inside pen** is used if it is being viewed from the inside.

The **number of lines** determines how many lines are used in the wire frames -- a larger value gives a more realistic picture, but one which takes a little longer to draw. Where it is necessary to keep the display simple you may set the number of lines to 2.

The number of lines drawn for a plane shape is controlled by the **grid density**, which is given in terms of the length of the scale bar on the 3D view. A density of $d$ means that there are $d$ lines per scale bar length: higher density values give a finer grid, which may take longer to draw. Planes extend to infinity in all directions, but only a part of the infinite plane local to the view centre is drawn.

The number of lines is used only for the drawing of the shape. It does *not* have any affect on the calculations: these are performed with the precise geometry defined for the shape.

For wire frame shapes the shape is drawn using the wire frame data.

For label shapes, which have no surface to draw, you specify only the **axis pen colour** to be used with the draw local axes option.

### Shaded Drawing
By default, for shaded 3D views, shapes are drawn as solid objects with their given geometry.

Alternatively the object can be represented by an imported 3D model by specifying the **shaded drawing file**. Supported formats:
1. Microsoft's DirectX .x file format
2. Wavefront .obj format
3. Wamit .gdf, .fdf or .csf panel mesh
4. Aqwa .dat panel mesh
5. Hydrostar .hst panel mesh
6. Sesam .fem panel mesh
7. Nemoh .dat panel mesh
8. Gmsh .msh panel mesh

If you use a relative path then the path will be taken as relative to the folder containing the OrcaFlex file.

#### Draw Size
(.x, .obj) Allows you to scale the drawing. All directions are scaled equally such that the longest side in the drawing is drawn to the given draw size. The longest side is calculated by fitting the smallest possible cuboid around the vertices of the shaded drawing, aligned with the shaded drawing's local axes. Set draw size to '~' to display the drawing using the absolute coordinates as specified in the drawing file.

If you use a value of '~' for draw size, then OrcaFlex uses the coordinates in the drawing file directly, taking them to be in the prevailing OrcaFlex units. If these coordinates use a different length unit from your OrcaFlex model, then you should define them in an auxiliary file called `AdditionalInformation.txt`. The file is a simple YAML file:
```yaml
Units: m # possible values m, mm, ft, in, km, cm
```

#### Culling Mode
(.x, .obj) Enables an optimisation where only faces towards the viewer are drawn. Backward-facing faces are culled. There are different conventions (clockwise or anticlockwise) for the outward facing direction -- it is usually immediately apparent by trial and error which option is correct.

Culling requires that the faces defined in the drawing file have their outward-facing directions defined correctly. If this is not the case, then the object will not display correctly; typically, sections of the object will be missing. This problem is usually resolved by disabling culling.

#### Mirror in Plane
(.x, .obj) Allows you to mirror the whole 3D model about the specified plane. Note that the axes refer to the 3D drawing axes rather than the OrcaFlex axes.
- For .x files, OrcaFlex assumes a left-handed axis convention
- For .obj files, OrcaFlex assumes a right-handed axis convention

These assumptions may not be appropriate for your mesh file, so this option allows you to adjust the rendering. Mirroring in a plane switches between left-handed and right-handed conventions. A common sign that the coordinate convention needs switching is if asymmetric features or text on the model appear mirrored in the shaded view.

#### Panel Mesh Options
For panel mesh files you must specify the **mesh length units** and the **mesh symmetry** (none, xz plane, yz plane, or xz and yz planes). Mesh symmetry is used to generate additional panels implied by symmetry.

For panel mesh files that support multiple bodies or structures, you must specify the **body number** to be imported.

For panel mesh files that define dry panels (above waterline), you must specify whether to **import dry panels**.

**Shaded drawing origin** defines the origin of the shaded drawing with respect to the shape's local axis system. **Shaded drawing orientation** allows you to reorient the shaded drawing to match the shape's axis system.

### Shaded Drawing Plane Translucency (planes only)
Controls how translucent the plane appears in shaded graphics mode. A value of 0% gives an opaque surface: nothing behind the surface will be visible. A value of 100% specifies transparency and gives a completely see-through surface.

**Note:** This value is not used if an imported 3D model is used to draw the shape.

### Wire Frame Shapes
For wire frame shapes the shape is drawn either using the wire frame data, or with the imported 3D model. If no imported 3D model is specified then the wire frame data is used in the same way as by other objects with wire frame data, e.g. vessels and 6D buoys.

## Cross-References
- [[Shapes.md|Shapes]] -- overview of all shape types
- [[Shapes,Wireframe.md|Shapes: Wire frame]] -- wire frame shape drawing
- [[Shapes,Planes.md|Shapes: Planes]] -- plane shape with translucency option
- [[Shapes,Labels.md|Shapes: Labels]] -- label shapes (axis pen only)
- [[Shadedgraphics.md|Shaded graphics]] -- shaded view mode
- [[Importing3Dmodels.md|Importing 3D models]] -- importing for shaded drawing
- [[Importingwireframedrawingdata.md|Importing wire frame drawing data]] -- importing panel mesh data
- [[Relativepaths.md|Relative paths]]
