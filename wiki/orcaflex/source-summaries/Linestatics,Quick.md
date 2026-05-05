---
title: "Line statics: Quick"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linestatics,Quick.htm"
toc_path: "Theory|Static analysis|Line statics"
source_hash: "24b33e75114125ecb04497f296f62653ff804c35.html"
topics: ["statics", "line-statics", "quick", "reset-state", "3d-view"]
entities_referenced: ["Line"]
concepts_referenced: ["line-statics", "quick-method", "reset-state", "catenary", "equilibrium"]
related_pages: ["Linestatics.md", "Linestatics,Catenary.md", "Modelstates.md"]
last_ingested: "2026-05-05"
---
# Line statics: Quick

## Summary
The quick method is a fast, robust line statics method whose main purpose is to draw the line in the 3D view when the model is in reset state. It produces a crude catenary shape that ignores most effects including buoyancy, drag, bending and torsional stiffness, and seabed/solid interaction. It only accounts for the line's average weight per unit length and axial elasticity, so it is not usually an equilibrium position.

## Key Content

### Purpose
The quick method is designed to be both **fast and robust** because its main purpose is to **draw the line on the 3D view in reset state**.

### What it ignores
It results in a crude catenary shape which ignores most effects, including:
- Buoyancy
- Drag
- Bending stiffness
- Torsional stiffness
- Interaction with seabed and solids

In fact the position set by the quick method only allows for the line's **average weight per unit length** and **axial elasticity**, so it is **not** usually an equilibrium position (though for simple cases it may be quite close).

## Cross-References
- [[Linestatics.md|Line statics]] -- overall line statics process
- [[Linestatics,Catenary.md|Catenary method]] -- the more complete catenary method (fallback destination)
- [[Modelstates.md|Model states]] -- reset state
