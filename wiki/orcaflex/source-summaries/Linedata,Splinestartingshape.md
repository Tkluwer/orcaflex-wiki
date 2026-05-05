---
title: "Line data: Spline starting shape"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linedata,Splinestartingshape.htm"
toc_path: "Modelling, data and results|Lines|Line data"
source_hash: "8ff64194a9437c12d1320a3c811f77dd3e0b5c26.html"
topics: ["line", "spline", "starting shape", "step 1 statics", "control points", "line data"]
entities_referenced: ["Line"]
concepts_referenced: ["spline starting shape", "step 1 statics", "control points", "as-laid tension", "spline order"]
related_pages: ["Linedata,Statics.md", "3Dviews.md", "Linedata,Drawing.md"]
last_ingested: "2026-05-05"
---
# Line data: Spline starting shape

## Summary
This page documents the spline starting shape data, used when the **spline** method is selected for step 1 statics. The spline shape is controlled by an order parameter (controlling smoothness; order 3 is typical) and a set of control points in 3D space. The first and last control points are constrained to the line ends. The line is stretched to the specified as-laid tension and laid out along the spline curve. For free ends the line follows the curve's final direction if the end does not land exactly; for connected ends the curve is automatically expanded/contracted.

## Key Content

The spline starting shape data are required if the **spline** method is selected for step 1 statics.

### Order
This controls the smoothness of the spline shape; generally, order 3 is reasonable. The higher the order, the smoother the resulting curve. The order cannot exceed the number of spline points.

### Control points
The line shape is defined by a number of control points. The first and last control points are constrained to be at the line ends A and B respectively; OrcaFlex generates a smooth curve between the first and last control points and passing near to the intermediate control points. These intermediate points may be adjusted to 'pull' the curve into the desired shape, either by editing the **X**, **Y** and **Z** values on the line data form or by dragging the control points drawn on a wire frame 3D view.

The line is stretched to the specified as-laid tension and laid out along the spline curve, starting at end A and working towards end B.

For a line with a **free** end the line is laid out along the curve until end B is reached. If the length around the curve is not equal to the stretched line length then the end will either fall short of the end or lie beyond it (following the continuation of the curve in its 'final' direction).

For a line with an end connection which is **fixed** end, **anchored**, or made to some object, the curve is automatically expanded or contracted to allow the end to lie at the specified end position.

### Drawing
The data which control the drawing, or not, of the spline and the pen used, are on the line drawing page.

## Cross-References
- [[Linedata,Statics.md|Line data: Statics]] -- step 1 statics method selection and as-laid tension
- [[3Dviews.md|3D Views]] -- wire frame 3D view for dragging control points
- [[Linedata,Drawing.md|Line data: Drawing]] -- drawing controls for the spline
