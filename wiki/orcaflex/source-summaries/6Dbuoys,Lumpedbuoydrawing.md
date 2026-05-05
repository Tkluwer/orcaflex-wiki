---
title: "6D buoys: Lumped buoy drawing"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/6Dbuoys,Lumpedbuoydrawing.htm"
toc_path: "Modelling, data and results|6D buoys"
source_hash: "20e9577691af92a7219f03870dfb0ad3935d834d.html"
topics: [6d-buoys, lumped-buoys, drawing, wire-frame, shaded-graphics, vertices, edges, panels, external-file]
entities_referenced: [6D Buoy, Lumped Buoy]
concepts_referenced: [wire frame drawing, shaded graphics, vertices, edges, panels, convex hull, contact forces, panel mesh files]
related_pages: ["6Dbuoys.md", "6Dbuoys,Shadeddrawing.md", "6Dbuoytheory,Contactforces.md", "Importingwireframedrawingdata.md"]
last_ingested: "2026-05-05"
---
# 6D buoys: Lumped buoy drawing

## Summary
This page covers the wire frame drawing data for lumped buoys, which defines how the buoy is rendered in both wire frame and shaded 3D views. The wire frame data (vertices) are also used to calculate contact interactions with shapes and the seabed. The page explains vertex definitions, wire frame symmetry, three alternative methods for specifying the wire frame (edges, panels, or panels from an external file), and how the wire frame data is interpreted differently in wire frame versus shaded graphics modes.

## Key Content

The drawing data, represented by a set of **vertices** and either **edges** or **panels**, are used to draw the lumped buoy in both wire frame and, by default, shaded views. The wire frame data (specifically the vertices) are also used to calculate the interaction of the buoy with shapes and the seabed.

The **wire frame origin** is defined relative to the buoy axes $\Bxyz$, and the vertices are in turn defined by giving their coordinates relative to the wire frame origin.

**Wire frame symmetry** can be one of **none**, **xz plane**, **yz plane** or **xz and yz planes**. If wire frame symmetry is specified then the vertices, edges and panels are reflected in the specified symmetry plane or planes to generate additional vertices, edges and panels that are implied by the symmetry.

### Wire frame type

The **wire frame type** determines how the wire frame is specified:

1. **Edges**: The edges are defined by pairs of vertices, referred to by index.
2. **Panels**: Each panel is defined by four vertex indices. When the vertex indices are distinct, a quadrilateral panel is defined. Triangular panels can be defined by duplicating one of the vertex indices.
3. **Panels, external file**: The vertices and panels are defined in an external panel mesh file. Additional information must be provided to specify how to interpret the panel mesh file. This additional information is the same as is provided when importing wire frame data from panel mesh files.

Wire frame data can be imported from panel mesh files. When this is done, the data is imported into the OrcaFlex internal model data, and the wire frame type will be either edges or panels, depending on the choice made at the point of import.

**Note on internal vs external file storage**: Importing wire frame data from panel mesh files performs a very similar function as using an external file as the wire frame type. The key difference is where the data for the panels resides. When importing, the data is brought into the OrcaFlex model and saved as part of that model. The connection with the panel mesh file is only needed at the point of import. When using an external file as the wire frame type, the panel mesh is read whenever OrcaFlex loads the model.

- If the same wire frame data is used for many different model files, keeping the wire frame data as an external file can reduce file storage requirements. Another benefit is that there are no limits placed on the number of vertices and panels that define the wire frame (there are such limits when the data are stored internally, for reasons of file format compatibility).
- If the wire frame data are stored internally, model files are stand-alone and so can be copied and shared without having to also copy and share external panel mesh files.

### Wire frame (view mode)

In the wire frame view, the **pen** data are used to draw the given set of edges or panels. When specified by edges, the **edge diameter** values are ignored in this case.

### Shaded drawing

In shaded graphics view, only the pen colour is used. The pen thickness and style are not used.

If the wire frame is specified by panels, then these panels are drawn. Any quadrilateral panels are split into two triangular panels.

When the wire frame is specified by edges, the appearance depends on the **edge diameter**. If the edge diameter is ~ then that edge will be used to build a convex shape. If the edge diameter is given a numerical value, then that edge is drawn as a cylinder with the given diameter. Note that you can use a mixture of edge diameters (some defined, some set to '~') to combine both filled-in and framework shapes.

**Note**: The convex shape generated from the edge data for the shaded graphics view is sometimes a poor representation of the buoy. Because of this it may be preferable to specify the wire frame data by panels.

## Cross-References

- [[6Dbuoys.md|6D buoys]] -- parent entity
- [[6Dbuoys,Shadeddrawing.md|Shaded drawing]] -- shaded drawing options
- [[6Dbuoytheory,Contactforces.md|Contact forces]] -- how wire frame vertices are used for contact calculations
- [[Importingwireframedrawingdata.md|Importing wire frame drawing data]] -- import procedure
