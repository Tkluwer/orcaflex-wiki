---
title: "Vessel types: Shaded drawing"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseltypes,Shadeddrawing.htm"
toc_path: "Modelling, data and results|Vessels|Vessel types"
source_hash: "8247639bbfd70cd0cf74526246ffdc708572ed14.html"
topics: [vessel types, shaded drawing, 3D views, wire frame, imported 3D model, graphics, vessel length scaling]
entities_referenced: [Vessel, VesselType]
concepts_referenced: [shaded drawing, wire frame data, convex hull, imported 3D model, culling mode, mirror plane, panel mesh, draw size, vessel scaling, dry panels, mesh symmetry]
related_pages: [3Dviews.md, Vesseltypes,Drawing.md, Shadedgraphics.md, Importing3Dmodels.md, Relativepaths.md, Generaldata.md, Vesseldata.md, Vesseltypes,Structure.md]
last_ingested: "2026-05-05"
---
# Vessel types: Shaded drawing

## Summary
This page describes how vessel types are drawn in shaded 3D views, mirroring the content in Vessel data: Shaded drawing but for the vessel type level. By default, wire frame data is used; alternatively, an imported 3D model can be specified. The page covers the convex hull algorithm for edge-based wire frames, supported imported model formats (.x, .obj, and various panel mesh formats), draw size scaling, culling mode, mirror-in-plane options, panel mesh settings (mesh length units, mesh symmetry, body number, dry panels), shaded drawing origin/orientation, and vessel length scaling applied when vessel length differs from vessel type length.

## Key Content

### Wire frame data
By default, for shaded 3D views, vessels are drawn using the wire frame data.

If the wire frame data is specified by panels, then these are used directly to define a surface. This typically results in a good representation and is usually preferable.

When the wire frame is specified by edges, OrcaFlex generates a surface using the following procedure:

1. Edges with numerical diameter (not '~') are drawn as cylinders (for non-solid parts like latticework) and excluded from further processing.
2. Remaining edges partition vertices into sets of connected vertices (connected by a path of edges).
3. For each set of connected vertices, the smallest convex hull enclosing the set is drawn.

This algorithm does not always produce expected results. In the illustrated example, a green vessel's superstructure and hull share vertices (single convex hull), while a red vessel's do not (two separate convex hulls, better representation).

### Imported drawing data
Alternatively, an imported 3D model can be specified via the **shaded drawing file**, supporting the same formats as vessel data: DirectX .x, Wavefront .obj, Wamit .gdf/.fdf/.csf, Aqwa .dat, Hydrostar .hst, Sesam .fem, Nemoh .dat, Gmsh .msh.

**Draw size** (.x, .obj): scales the drawing equally in all directions so the longest side fits the given draw size (or '~' for absolute coordinates). When '~' is used with different length units, an AdditionalInformation.txt YAML file can specify the units.

**Culling mode** (.x, .obj): enables optimization where only forward-facing faces are drawn. Requires correct outward-facing direction definition; incorrect faces cause missing sections.

**Mirror in plane** (.x, .obj): mirrors the 3D model about a specified plane. .x files assumed left-handed; .obj files assumed right-handed.

**Panel mesh settings**: mesh length units, mesh symmetry, body number (for multi-body formats), and dry panel import option.

**Shaded drawing origin**: defines the origin with respect to the vessel type's local axis system. **Shaded drawing orientation** allows reorientation to match the vessel type's axis system.

### Vessel length scaling
If the vessel length and the vessel type length are different then the shaded drawing is scaled accordingly. This scaling is applied in addition to the scaling specified by the draw size.

## Cross-References
- [[3Dviews.md]] -- shaded 3D views
- [[Vesseltypes,Drawing.md]] -- wire frame data definition
- [[Shadedgraphics.md]] -- importing 3D models
- [[Importing3Dmodels.md]] -- Wavefront .obj format
- [[Relativepaths.md]] -- relative path specification
- [[Generaldata.md]] -- OrcaFlex units
- [[Vesseldata.md]] -- vessel length for scaling
- [[Vesseltypes,Structure.md]] -- vessel type length
