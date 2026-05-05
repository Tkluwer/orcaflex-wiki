---
title: "Line data: Drawing"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linedata,Drawing.htm"
toc_path: "Modelling, data and results|Lines|Line data"
source_hash: "e714996c974325a5f436e38c32c149d3b037793f.html"
topics: ["line", "drawing", "visualisation", "nodes", "segments", "contact", "catenary", "slug-flow", "node-axes", "linedata"]
entities_referenced: ["Line", "LineType"]
concepts_referenced: ["wire-frame-drawing", "shaded-drawing", "node-drawing", "segment-pen", "contact-drawing", "analytic-catenary-solution-grid", "covered-sections", "node-axes-colors", "track-spline-drawing", "slug-flow-drawing"]
related_pages: ["Linedata.md", "Linetypes,Drawing.md", "Linetypes,Contactdata.md", "Linedata,Seabed.md", "Linedata,Contents.md", "Lines,Analyticcatenary.md", "Linestatics,Prescribed.md", "Linedata,Splinestartingshape.md", "Preferences.md", "Howobjectsaredrawn.md"]
last_ingested: "2026-05-05"
---
# Line data: Drawing

## Summary
This page documents the drawing/visualisation options for OrcaFlex lines. It covers how nodes are drawn (as discs or spheres based on wire frame or shaded mode), pens for segment drawing (with three options: line type pen, section pen, or whole line pen), contact drawing for nodes and segments interacting with seabed/elastic solids/other lines, drawing of covered (buried) sections, the analytic catenary solution grid display, node axes colouring, track/spline drawing for prescribed or spline starting shapes, and slug flow visualisation within the line.

## Key Content

### Nodes
You can define the colour, line style and thickness of the pens used for drawing the nodes and sections of the line. For wire frame drawing, nodes are drawn as circular discs with diameter equal to the [outer contact diameter](Linetypes,Contactdata.htm#LineTypeOuterContactDiameter). For shaded drawing, they are drawn as spheres with diameter equal to the [outer contact diameter](Linetypes,Contactdata.htm#LineTypeOuterContactDiameter). In each case, you can turn the node drawing on or off completely.

### Contact
The contact pen is used when drawing nodes and segments which are in contact with the seabed, elastic solids and other lines. You can turn the drawing on or off completely with the **draw contact** check box.

### Segments
There is a choice for which pen is used to draw the segments:

1. **Line type pen**: the segments are drawn using the [line type pen](Linetypes,Drawing.htm#LineTypePen) defined on the line types data form, allowing you to distinguish between sections of different line *types*.
2. **Section pen**: the segments are drawn using the section pen defined on the line data form, allowing you to distinguish between line *sections*.
3. **Whole line pen**: all segments of the line are drawn using the line pen, as defined on the line data form.

### Covered Sections
If the line has any [covered sections](Linedata,Seabed.htm#CoveredSections), then you can use the **draw covered sections** check box to control whether these should be [drawn](Howobjectsaredrawn.htm).

### Analytic Catenary Solution Grid
For lines that use the [analytic catenary](Lines,Analyticcatenary.htm) representation, the **draw solution grid** check box can be used to display the [grid points](Lines,Analyticcatenary.htm#SolutionGrid) at which analytic catenary solutions have been found. Each grid point is drawn at a fixed distance relative to the bottom end of the line (the anchor) in the vertical plane containing both line ends. The orientation of this plane may change if the top end of the line moves during a simulation.

### Node Axes Colours
Node axis directions $(x, y, z)$ can be given individual colours. This helps distinguish between $x$ and $y$ directions in particular, thus making component results easier to interpret. The node axes are drawn optionally and turned on or off by the [node axes](Preferences.htm#PreferencesDrawNodeAxes) [preference](Preferences.htm) or the `CTRL+ALT+Y` shortcut.

### Track / Spline
For lines with [prescribed](Linestatics,Prescribed.htm) or [spline](Linedata,Splinestartingshape.htm) starting shape, you can control the pen with which the prescribed track or spline is drawn. You can turn the drawing on or off completely with the **draw track/spline** check box.

### Slug Flow
For lines with [slug flow](Linedata,Contents.htm#SlugFlow) contents method, you can control the pen with which the slugs within the line are drawn. You can turn the drawing on or off completely with the **draw slug flow** check box.

## Cross-References
- [[Linedata.md|Line data]] -- parent page for line data
- [[Linetypes,Drawing.md|Line type: Drawing]] -- line type pen definition
- [[Linetypes,Contactdata.md|Line type: Contact data]] -- outer contact diameter used for node drawing
- [[Linedata,Seabed.md|Line data: Seabed]] -- covered sections
- [[Linedata,Contents.md|Line data: Contents]] -- slug flow contents method
- [[Lines,Analyticcatenary.md|Lines: Analytic catenary]] -- analytic catenary representation and solution grid
- [[Linestatics,Prescribed.md|Line statics: Prescribed]] -- prescribed starting shape
- [[Linedata,Splinestartingshape.md|Line data: Spline starting shape]] -- spline starting shape
- [[Preferences.md|Preferences]] -- node axes drawing preference
- [[Howobjectsaredrawn.md|How objects are drawn]] -- general drawing behaviour
