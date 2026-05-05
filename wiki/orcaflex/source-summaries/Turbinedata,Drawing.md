---
title: "Turbine data: Drawing"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Turbinedata,Drawing.htm"
toc_path: "Modelling, data and results|Turbines|Turbine data"
source_hash: "754ff411e79c01137e8ff617ba091759629f36ef.html"
topics: [turbines, drawing, shaded-graphics, 3d-models, wire-frame, pen, hub, blades, tower, node-axes, imported-drawing, culling]
entities_referenced: [Turbine]
concepts_referenced: [wire frame drawing, shaded drawing, 3D model import, culling mode, coordinate handedness, node structural frames, pen colours]
related_pages: ["Turbinedata.md", "Turbinedata,Hub.md", "Turbinedata,Bladeprofile.md", "Turbines.md", "Turbinetheory,Blades.md", "3Dviews.md", "Shadedgraphics.md", "Preferences.md", "Importing3Dmodels.md", "Generaldata.md"]
last_ingested: "2026-05-05"
---
# Turbine data: Drawing

## Summary
This page covers the drawing data for wind turbines, including wire frame drawing options for the turbine frame, hub, blades, and tower, as well as node axes colours. It also covers the shaded drawing options: by default turbines are drawn as solid objects based on hub radius and blade geometry, but imported 3D models can be used instead. The same comprehensive set of external file options (draw size, culling, mirror in plane, mesh units, symmetry, etc.) is described, with the turbine-specific note that the 3D model rotates with the main rotor shaft.

## Key Content

### Wire frame drawing

**Turbine frame pen**: The pen used to draw the turbine frame.

**Draw hub, hub pen**: Whether the hub and hub frame are drawn, and the pen used.

**Draw blades, blade pen**: Whether the blades are drawn, and their pen.

**Node axes colours**: Blade node structural frame axes $(x, y, z)$ can be drawn in different colours, helping identify $x$ and $y$ directions for interpreting results. The drawing of node axes is controlled by the node axes preference.

**Draw tower, tower pen**: Whether the tower is drawn, and its pen.

### Shaded drawing

By default, for shaded 3D views, turbines are drawn as solid objects based on their hub radius and blade geometry. The hub is drawn as a circular cylinder; the blade segments as elliptic cylinders.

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

**Draw size** (.x, .obj): Scales the drawing equally such that the longest side is drawn to the given size. Set to '~' to use absolute coordinates from the drawing file. If '~' is used and the coordinates use a different length unit, define them in `AdditionalInformation.txt`:
```
Units: m # possible values m, mm, ft, in, km, cm
```

**Culling mode** (.x, .obj): Only faces towards the viewer are drawn for performance. The user must determine the correct winding convention (clockwise or anticlockwise) by trial and error. Culling requires correct outward-facing directions; if incorrect, sections of the object will be missing -- disabling culling usually resolves this.

**Mirror in plane** (.x, .obj): Mirror the 3D model about the specified plane using 3D drawing axes. OrcaFlex assumes left-handed convention for .x files and right-handed for .obj files. Mirroring switches between conventions. Asymmetric features or text appearing mirrored is a common sign that switching is needed.

**Panel mesh files** require: mesh length units, mesh symmetry (none, xz plane, yz plane, or xz and yz planes), body number (for multi-body formats), and import dry panels option.

**Shaded drawing origin**: Defines the origin of the shaded drawing with respect to the turbine's local axis system.

**Shaded drawing orientation**: Allows reorienting the shaded drawing to match the turbine's axis system. The 3D model rotates with the main rotor shaft.

**Note**: The 3D model is drawn in addition to the default hub and blade drawing. Typically you would suppress one or both by unchecking **draw hub** or **draw blades**. For example, you might allow default drawing of the blades, but suppress default drawing of the hub and replace it with a more realistic 3D model.

## Cross-References

- [[Turbinedata.md|Turbine data]] -- parent data form
- [[Turbinedata,Hub.md|Hub data]] -- hub radius
- [[Turbinedata,Bladeprofile.md|Blade profile]] -- blade geometry for default drawing
- [[Turbines.md|Turbines]] -- turbine frame and tower definition
- [[Turbinetheory,Blades.md|Theory: blades]] -- node structural frames
- [[3Dviews.md|3D views]] -- graphics mode
- [[Shadedgraphics.md|Shaded graphics]] -- importing 3D models
- [[Preferences.md|Preferences]] -- node axes drawing preference
- [[Importing3Dmodels.md|Importing 3D models]] -- Wavefront .obj details
- [[Generaldata.md|General data]] -- OrcaFlex units
