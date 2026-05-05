---
title: "Importing wire frame drawing data"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Importingwireframedrawingdata.htm"
toc_path: "User interface|3D views"
source_hash: "59cac22dda9d7228a5ea4012cb5bb9be04333d40.html"
topics: [user-interface, 3d-views, wire-frame, importing, panel-mesh, drawing-data, vertices, edges, panels]
entities_referenced: []
concepts_referenced: [wire-frame-drawing, panel-mesh, mesh-import, mesh-symmetry, mesh-length-units, import-origin, dry-panels, wire-frame-type]
related_pages: ["3Dviews.md", "Importing3Dmodels.md", "Shadedgraphics.md"]
last_ingested: "2026-05-05"
---
# Importing wire frame drawing data

## Summary
This page describes how to import wire frame drawing data from panel mesh files into OrcaFlex. Supported formats include Wamit, Aqwa, Hydrostar, Sesam, Nemoh, Gmsh, and Wavefront OBJ. The import replaces any existing vertices, edges, and panels with the imported values. Parameters control file format, length units, symmetry, body number selection, origin translation, and whether to include dry (above waterline) panels. Duplicate vertices and edges are automatically removed.

## Key Content

### Supported file formats
It is possible to import wire frame drawing data from certain panel mesh files. The currently supported file formats are:

1. Wamit `.gdf`, `.fdf` or `.csf` panel mesh
2. Aqwa `.dat` panel mesh
3. Hydrostar `.hst` panel mesh
4. Sesam `.fem` panel mesh
5. Nemoh `.dat` panel mesh
6. Gmsh `.msh` panel mesh
7. Wavefront `.obj` panel mesh

To import such files, you must specify the data described below and then click the **import** button. Any existing vertices, edges and panels will be replaced by the imported values.

**Note:** OrcaFlex removes any duplicate vertices and edges. This is done to improve drawing performance and minimise memory footprint.

### Import parameters

#### Mesh file
The file name of the mesh file to be imported.

#### Wire frame type
Determines whether the imported wire frame is specified by **edges** or **panels**. It is generally preferable to specify the wire frame using panels because this will usually give a better representation of the object in the shaded graphics view. It may be useful to import the mesh as edges if the data needs to be read by an older version of OrcaFlex that does not support wire frames specified by panels.

#### Mesh format
The format of the mesh file.

#### Mesh length units
The length units used in the mesh file. OrcaFlex uses this to scale the mesh panels to match the units system of the OrcaFlex model.

#### Mesh symmetry
Can be one of the following values: **none**, **xz plane**, **yz plane** or **xz and yz planes**.

#### Mesh body number
Specifies which body is to be imported, for panel mesh files that support multiple bodies or structures.

#### Import origin
This data allows OrcaFlex to translate between the OrcaFlex body origin and the mesh file body origin. The import origin defines the location of the mesh file body origin, specified relative to the OrcaFlex body origin.

#### Import dry panels
Specifies whether to import panels that are above the waterline (dry panels), for panel mesh files that support dry panels.

## Cross-References
- [[3Dviews.md|3D views]]
- [[Shadedgraphics.md|Shaded graphics]]
- [[Importing3Dmodels.md|Importing 3D models]]
