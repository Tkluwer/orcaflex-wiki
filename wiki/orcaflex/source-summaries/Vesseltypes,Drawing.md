---
title: "Vessel types: Drawing"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseltypes,Drawing.htm"
toc_path: "Modelling, data and results|Vessels|Vessel types"
source_hash: "723497d6c974230d1b712c416e608a45b06e19c5.html"
topics: [vessel types, drawing, wire frame, vertices, edges, panels, 3D views, shaded graphics, external panel mesh]
entities_referenced: [Vessel, VesselType]
concepts_referenced: [wire frame drawing, vertices, edges, panels, wire frame origin, wire frame symmetry, wire frame type, convex hull, shaded drawing, edge diameter]
related_pages: [Vessels.md, 3Dviews.md, Shadedgraphics.md, Vesseltypes,Shadeddrawing.md, Vesseldata,Drawing.md, Importingwireframedrawingdata.md]
last_ingested: "2026-05-05"
---
# Vessel types: Drawing

## Summary
This page describes the drawing data for vessel types, represented by vertices and either edges or panels. These data are used to draw vessels of this type in wire frame and shaded views. The page covers wire frame origin, symmetry, wire frame types (edges, panels, or panels from external file), pen data for wire frame mode, and shaded drawing appearance when using edges (convex hull generation and edge diameter cylinders). It also contrasts importing wire frame data with using external panel mesh files.

## Key Content

The drawing data, represented by a set of **vertices** and either **edges** or **panels**, are used to draw each vessel of this type in both wire frame and, by default, shaded views (more elaborate vessel shaded drawings may also be used).

Each individual vessel has in addition its own set of drawing data, which may be used to represent any vessel-specific features.

The drawing data do not affect the mathematical model in any way -- they are purely for drawing 3D views. The vertices, edges and panels follow the motions of the vessel. They can also be used to represent, say, a spar or other equipment attached to the vessel, so that you can then look for clashing with other parts of the system.

### Wire frame definition
The **wire frame origin** is defined relative to the vessel axes $\Vxyz$, and the vertices are in turn defined by giving their coordinates relative to the wire frame origin.

**Wire frame symmetry** can be one of **none**, **xz plane**, **yz plane** or **xz and yz planes**. If wire frame symmetry is specified then the vertices, edges and panels are reflected in the specified symmetry plane or planes to generate additional vertices, edges and panels that are implied by the symmetry.

**Wire frame type** determines how the wire frame is specified:

1. When specified by **edges**, edges are defined by pairs of vertices, referred to by index.
2. When specified by **panels**, each panel is defined by four vertex indices. When the vertex indices are distinct, a quadrilateral panel is defined. Triangular panels can be defined by duplicating one of the vertex indices.
3. When specified by **panels, external file**, the vertices and panels are defined in an external panel mesh file. Additional information must be provided to specify how to interpret the panel mesh file, the same as when importing wire frame data from panel mesh files.

Wire frame data can be imported from panel mesh files. When this is done, the data is imported into the OrcaFlex internal model data, and the wire frame type will be either edges or panels.

**Note on importing vs external files:** Importing brings the data into the OrcaFlex model and saves it as part of that model. Using an external file reads the panel mesh whenever OrcaFlex loads the model. Keeping wire frame data as an external file can reduce file storage requirements when the same data is used for many model files, and there are no limits on the number of vertices/panels. Having data stored internally makes model files stand-alone.

### Wire frame view
In the wire frame view, the **pen** data are used to draw the given set of edges or panels. When specified by edges, the **edge diameter** values are ignored.

### Shaded drawing
In shaded graphics view, only the pen colour is used. The pen thickness and style are not used.

If the wire frame is specified by panels, then these panels are drawn. Any quadrilateral panels are split into two triangular panels.

When the wire frame is specified by edges, the appearance depends on the **edge diameter**. If the edge diameter is ~ then that edge will be used to build a convex shape. If the edge diameter is given a numerical value, then that edge is drawn as a cylinder with the given diameter. You can use a mixture of edge diameters (some defined, some set to '~') to combine both filled-in and framework shapes.

**Note:** The convex shape generated from the edge data for the shaded graphics view is sometimes a poor representation of the vessel. Because of this it may be preferable to specify the wire frame data by panels.

## Cross-References
- [[Vessels.md]] -- vessel objects using this type's drawing
- [[3Dviews.md]] -- wire frame and shaded 3D views
- [[Shadedgraphics.md]] -- shaded graphics mode
- [[Vesseltypes,Shadeddrawing.md]] -- more elaborate shaded drawings
- [[Vesseldata,Drawing.md]] -- vessel-specific drawing data
- [[Importingwireframedrawingdata.md]] -- importing wire frame data from panel mesh files
