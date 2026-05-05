---
title: "Line statics: Spline"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linestatics,Spline.htm"
toc_path: "Theory|Static analysis|Line statics"
source_hash: "b60d992cf2a7b3bbbe8df14723f3619d6cfe92e5.html"
topics: ["statics", "line-statics", "spline", "Bezier", "starting-shape", "control-points"]
entities_referenced: ["Line"]
concepts_referenced: ["line-statics", "spline-method", "Bezier-curve", "starting-shape", "as-laid-tension"]
related_pages: ["Linestatics.md", "Linestatics,Fullstatics.md", "Linedata,Splinestartingshape.md", "Linedata,Statics.md"]
last_ingested: "2026-05-05"
---
# Line statics: Spline

## Summary
The spline method gives a line an initial shape based on a user-defined smooth Bezier spline curve. It is not an equilibrium position, so full statics should be used as step 2 if the true equilibrium is required. The method scales the Bezier spline curve so the resulting line shape has the correct as-laid tension, as specified on the line data form.

## Key Content

### Method
The spline method gives the line an initial shape that is based on a user-defined smooth **Bezier spline curve**. It is therefore **not, in general, an equilibrium position** so, if you choose the spline method for step 1, you should also select **full statics** for step 2 if you want to obtain the true equilibrium position.

### Bezier curve specification
The Bezier curve is specified by giving a series of **control points** -- it is a curve that tries to follow those control points. The Bezier curve and its control points (marked by +) can be seen on the 3D view when in **reset state**. The smoothness of the spline can be controlled using the **spline order**.

### Scaling for correct tension
The spline method puts the line into a position that, as far as possible, follows the Bezier curve. However, the Bezier curve may have the wrong length (depending on how accurately the control points are set up), so the spline method **scales the Bezier spline curve up or down** until the resulting line shape has the correct **as laid tension**, as specified on the line data form.

## Cross-References
- [[Linestatics.md|Line statics]] -- overall line statics process, step 1 and step 2
- [[Linestatics,Fullstatics.md|Full statics]] -- recommended follow-on step 2 method
- [[Linedata,Splinestartingshape.md|Line data: Spline starting shape]] -- control points and spline order
- [[Linedata,Statics.md|Line data: Statics]] -- as laid tension
- [[Modelstates.md|Model states]] -- reset state
