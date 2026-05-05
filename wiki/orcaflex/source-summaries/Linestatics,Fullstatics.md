---
title: "Line statics: Full statics"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linestatics,Fullstatics.htm"
toc_path: "Theory|Static analysis|Line statics"
source_hash: "811fd592b1979233d95840b180c88210b78dda66.html"
topics: ["statics", "line-statics", "full-statics", "equilibrium", "bend-stiffness", "shapes"]
entities_referenced: ["Line"]
concepts_referenced: ["line-statics", "full-statics", "bend-stiffness", "shapes", "equilibrium", "step-2-statics"]
related_pages: ["Linestatics.md", "Linestatics,Catenary.md", "Linedata,Statics.md", "Staticanalysis.md"]
last_ingested: "2026-05-05"
---
# Line statics: Full statics

## Summary
The full statics calculation is the recommended step 2 line statics method because it includes all forces modelled in OrcaFlex -- particularly bend stiffness and interaction with shapes, which are omitted from the catenary calculation. Omitting these effects can result in significant shock loads at the start of a dynamic simulation. Full statics uses the step 1 result as its starting shape and iteratively finds the true equilibrium position.

## Key Content

### What full statics includes
The **full statics** calculation is a line statics calculation that includes **all forces modelled in OrcaFlex**. In particular it includes the effects of:
- **Bend stiffness**
- **Interaction with shapes**

These effects are omitted from the **catenary** calculation, and this sometimes results in significant shock loads at the start of the simulation when the effects of bend stiffness and shapes are introduced. Because the full statics calculation includes these effects, no such shock loads should occur when it is used.

### Recommendation
OrcaFlex recommends using **full statics for most cases**.

### Usage
To use full statics, set the **step 2 statics method** to **full statics** on the line data form.

Full statics needs a starting shape for the line, and it uses the specified **step 1 statics method** to obtain this; it then finds the equilibrium position from there. You should therefore set the step 1 statics method to give a reasonable starting shape.

## Cross-References
- [[Linestatics.md|Line statics]] -- overall line statics process, step 1 and step 2
- [[Linestatics,Catenary.md|Catenary method]] -- the catenary step 1 method which omits bend stiffness
- [[Linedata,Statics.md|Line data: Statics]] -- step 1 and step 2 method settings
- [[Staticanalysis.md|Static analysis]] -- overall statics analysis
