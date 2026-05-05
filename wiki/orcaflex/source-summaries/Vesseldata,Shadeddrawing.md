---
title: "Vessel data: Shaded drawing"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseldata,Shadeddrawing.htm"
toc_path: "Modelling, data and results|Vessels|Vessel data"
source_hash: "6c358d00976c0250e8f44c48284eeb58180947fb.html"
topics: [vessel, shaded drawing, 3D views, wire frame, imported 3D model, graphics, panel mesh]
entities_referenced: [Vessel]
concepts_referenced: [shaded drawing, wire frame data, convex hull, imported 3D model, culling mode, mirror plane, panel mesh, draw size, vessel axes]
related_pages: [Vesseldata,Drawing.md, 3Dviews.md, Shadedgraphics.md, Importing3Dmodels.md, Relativepaths.md, Generaldata.md, Vesseltheory,Framesofreference.md]
last_ingested: "2026-05-05"
---
# Vessel data: Shaded drawing

## Summary
This page describes how vessels are drawn in shaded 3D views. By default, the wire frame data is used, with the rendering method depending on whether edges or panels define the wire frame. Alternatively, an imported 3D model can be used. The page covers the convex hull algorithm for edge-based wire frames, supported imported model formats, scaling, culling, mirroring, panel mesh settings, and the shaded drawing origin and orientation.

## Key Content

### Wire frame data
By default, for shaded 3D views, vessels are drawn using the wire frame data.

The wire frame drawing data comprises vertices and either edges or panels, but OrcaFlex needs a solid surface for the shaded graphics representation. If the wire frame data is specified by panels, then these are used directly to define a surface. This typically results in a good representation of the object in shaded graphics view, and so it is usually preferable to specify the wire frame by panels where possible.

#### Edge-based wire frame procedure
When the wire frame is specified by edges, OrcaFlex uses the following procedure to generate a surface from the wire frame vertices and edges:

1. First any edges with numerical diameter (i.e. diameter not '~') are drawn as cylinders. This allows you to use such edges to visualise parts of the structure that are not solid, e.g. crane boom latticework. These edges are now handled and are excluded from the remainder of the procedure.
2. The remaining edges are used to partition the vertices into sets of connected vertices. Two vertices are deemed to be connected if there exists a path of edges between the two vertices.
3. Finally, for each set of connected vertices, the smallest convex hull enclosing the set is drawn.

This algorithm does not always generate the shaded drawings that you might expect. For the green vessel (illustrated) the superstructure and the hull share vertices, and so all vertices are connected. This gives a single convex hull. The red vessel's superstructure and hull do *not* share vertices, so there are two distinct sets of connected vertices resulting in two separate convex hulls and a more appropriate representation.

### Imported model data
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

**Draw size** (.x, .obj) allows you to scale the drawing. All directions are scaled equally such that the longest side in the drawing is drawn to the given draw size. This longest side is calculated by fitting the smallest possible cuboid around the vertices of the shaded drawing, aligned with the shaded drawing's local axes. The longest side is the length of the longest side of this cuboid.

Set draw size to '~' to display the drawing using the absolute coordinates as specified in the drawing file.

If you use a value of '~' for draw size, then OrcaFlex uses the coordinates in the drawing file directly, taking them to be in the prevailing OrcaFlex units. If these coordinates use a different length unit from your OrcaFlex model, then you should define them in an auxiliary file called AdditionalInformation.txt. The file is a very simple YAML file:

```
Units: m # possible values m, mm, ft, in, km, cm
```

**Culling mode** (.x, .obj): an optimisation where only faces towards the viewer are drawn. The backward-facing faces are culled. There are different conventions (clockwise or anticlockwise) for outward-facing direction specification. The user must determine the correct option by trial and error. If faces are defined incorrectly, sections of the object will be missing; disabling culling usually resolves this.

**Mirror in plane** (.x, .obj): allows mirroring the whole 3D model about the specified plane. The axes refer to the 3D drawing axes rather than OrcaFlex axes.

- For .x files, OrcaFlex assumes a left-handed axis convention.
- For .obj files, OrcaFlex assumes a right-handed axis convention.

When you choose to mirror in a plane, this switches from a left-handed to right-handed axis convention, or vice versa. A common sign that the coordinate convention needs switching is if asymmetric features, or text on the model, appear mirrored in the shaded view.

**Panel mesh files**: you must specify the **mesh length units** and **mesh symmetry** (none, xz plane, yz plane, or xz and yz planes). OrcaFlex uses length units to scale the mesh panels to match the units system of the OrcaFlex model. For panel mesh files that support multiple bodies, specify the **body number**. For panel mesh files defining dry panels (above waterline), specify whether to **import dry panels**.

**Shaded drawing origin**: defines the origin of the shaded drawing with respect to vessel local axes $\Vxyz$. Similarly, **shaded drawing orientation** allows reorientation of the shaded drawing to match the vessel's axis system.

## Cross-References
- [[Vesseldata,Drawing.md]] -- wire frame data for vessels
- [[3Dviews.md]] -- shaded and wire frame 3D view modes
- [[Shadedgraphics.md]] -- importing 3D models
- [[Importing3Dmodels.md]] -- Wavefront .obj format details
- [[Relativepaths.md]] -- relative path specification
- [[Generaldata.md]] -- OrcaFlex units
- [[Vesseltheory,Framesofreference.md]] -- vessel axes ($\Vxyz$)
