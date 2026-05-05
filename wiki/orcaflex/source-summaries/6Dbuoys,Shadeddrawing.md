---
title: "6D buoys: Shaded drawing"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/6Dbuoys,Shadeddrawing.htm"
toc_path: "Modelling, data and results|6D buoys"
source_hash: "fa5ad2d1efb69aea6e1cd86db39f319135b3ae58.html"
topics: [6d-buoys, drawing, shaded-graphics, 3d-models, wire-frame, convex-hull, imported-drawing, panel-mesh, culling]
entities_referenced: [6D Buoy, Spar Buoy, Towed Fish, Lumped Buoy]
concepts_referenced: [shaded drawing, wire frame, convex hull, 3D model import, culling mode, panel mesh, coordinate handedness, draw size, mesh symmetry]
related_pages: ["6Dbuoys.md", "6Dbuoys,Lumpedbuoydrawing.md", "6Dbuoys,Sparbuoyandtowedfishproperties.md", "3Dviews.md", "Shadedgraphics.md", "Importing3Dmodels.md", "Importingwireframedrawingdata.md", "Generaldata.md", "Relativepaths.md", "Preferences.md"]
last_ingested: "2026-05-05"
---
# 6D buoys: Shaded drawing

## Summary
This page describes how 6D buoys are rendered in shaded 3D views. By default, spar buoys and towed fish are drawn as solid objects based on their cylinder geometry, and lumped buoys use their wire frame data. The page covers the convex hull algorithm used when wire frame data is specified by edges, and the comprehensive set of options for importing 3D models from external files. Details are given on draw size, culling mode, mirror in plane, mesh units, symmetry, body number, dry panel import, and origin/orientation alignment.

## Key Content

### Wire frame data

By default, for shaded 3D views, spar buoys and towed fish are drawn as solid objects based on their cylinder geometry, and lumped buoys are drawn using their wire frame data.

The wire frame drawing data comprises vertices and either edges or panels, but OrcaFlex needs a solid surface for the shaded graphics representation. If the wire frame data is specified by panels, then these are used directly to define a surface. This typically results in a good representation of the object in shaded graphics view, so it is usually preferable to specify the wire frame by panels where possible.

When the wire frame is specified by edges, OrcaFlex uses the following procedure to generate a surface:

1. Any edges with numerical diameter (i.e. diameter not '~') are drawn as cylinders. This allows visualisation of parts of the structure that are not solid (e.g. crane boom latticework). These edges are excluded from the remainder of the procedure.
2. The remaining edges are used to partition the vertices into sets of connected vertices. Two vertices are deemed to be connected if there exists a path of edges between the two vertices.
3. Finally, for each set of connected vertices, the smallest convex hull enclosing the set is drawn.

This algorithm does not always generate expected shaded drawings. For example, two wire frame vessels may look the same in wire frame mode but differ in shaded mode: if the superstructure and hull share vertices, all vertices are connected giving a single convex hull; if they do not share vertices, two separate convex hulls result in a more appropriate representation.

### Imported drawing data

Alternatively the object can be represented by an imported 3D model by specifying the **shaded drawing file**. Supported formats:

1. Microsoft's DirectX .x file format
2. Wavefront .obj format
3. Wamit .gdf, .fdf or .csf panel mesh
4. Aqwa .dat panel mesh
5. Hydrostar .hst panel mesh
6. Sesam .fem panel mesh
7. Nemoh .dat panel mesh
8. Gmsh .msh panel mesh

Relative paths are taken as relative to the folder containing the OrcaFlex file.

**Draw size** (.x, .obj): Scales the drawing equally in all directions such that the longest side is drawn to the given size. The longest side is calculated by fitting the smallest possible cuboid around the vertices, aligned with the shaded drawing's local axes. Set draw size to '~' to use absolute coordinates from the drawing file.

If '~' is used for draw size, OrcaFlex uses coordinates directly in the prevailing OrcaFlex units. If these use a different length unit, define them in an auxiliary file `AdditionalInformation.txt`:
```
Units: m # possible values m, mm, ft, in, km, cm
```

**Culling mode** (.x, .obj): An optimisation that only draws faces towards the viewer. When enabled, backward-facing faces are culled for performance. Conventions for outward facing direction (clockwise or anticlockwise) must be determined by the user -- it is usually immediately apparent by trial and error which option is correct. If face directions are not defined correctly, sections of the object will be missing; disabling culling usually resolves this.

**Mirror in plane** (.x, .obj): Mirror the whole 3D model about the specified plane, using the 3D drawing axes (not OrcaFlex axes). This may be needed if the drawing axes convention doesn't match OrcaFlex assumptions:
- For .x files, OrcaFlex assumes left-handed axis convention.
- For .obj files, OrcaFlex assumes right-handed axis convention.

Mirroring in a plane switches from left-handed to right-handed convention (and vice versa). A common sign that switching is needed is asymmetric features or text appearing mirrored.

**Panel mesh files** require specification of:
- **Mesh length units**: to scale panels to match the OrcaFlex model units.
- **Mesh symmetry**: none, xz plane, yz plane, or xz and yz planes -- generates additional panels implied by symmetry.
- **Body number**: for formats supporting multiple bodies/structures (ignored otherwise).
- **Import dry panels**: whether to import panels above the waterline (ignored if format doesn't support dry panels).

**Shaded drawing origin**: Defines the origin of the shaded drawing with respect to the buoy's local axis system. This is needed because the shaded drawing and the buoy may have different origins.

**Shaded drawing orientation**: Allows reorienting the shaded drawing to match the buoy's axis system.

## Cross-References

- [[6Dbuoys.md|6D buoys]] -- parent entity
- [[6Dbuoys,Lumpedbuoydrawing.md|Lumped buoy drawing]] -- wire frame data for lumped buoys
- [[6Dbuoys,Sparbuoyandtowedfishproperties.md|Spar buoy properties]] -- cylinder geometry drawing
- [[3Dviews.md|3D views]] -- wire frame and shaded view modes
- [[Shadedgraphics.md|Shaded graphics]] -- importing 3D models
- [[Importing3Dmodels.md|Importing 3D models]] -- Wavefront .obj details
- [[Importingwireframedrawingdata.md|Importing wire frame drawing data]] -- import procedure
- [[Generaldata.md|General data]] -- OrcaFlex units
- [[Relativepaths.md|Relative paths]] -- path conventions
- [[Preferences.md|Preferences]] -- origin drawing preferences
