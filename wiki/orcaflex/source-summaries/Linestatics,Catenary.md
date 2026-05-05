---
title: "Line statics: Catenary"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linestatics,Catenary.htm"
toc_path: "Theory|Static analysis|Line statics"
source_hash: "698b4890e53ca9d5a9bd0bf3ffb376a0f7678799.html"
topics: ["statics", "line-statics", "catenary", "equilibrium", "seabed-touchdown", "compression"]
entities_referenced: ["Line"]
concepts_referenced: ["line-statics", "catenary-method", "catenary", "equilibrium", "bend-stiffness", "seabed-touchdown", "friction", "compression"]
related_pages: ["Linestatics.md", "Linestatics,Fullstatics.md", "Linestatics,Quick.md", "Linestatics,Whichmethodtouse.md", "Staticanalysis.md", "Frictiontheory.md"]
last_ingested: "2026-05-05"
---
# Line statics: Catenary

## Summary
The catenary method calculates an approximate equilibrium position for lines, ignoring bending and torsional stiffness and contact forces with other objects, but including weight, buoyancy, axial elasticity, current drag, seabed touchdown (with limitations), and friction. It is robust and efficient for most cases but cannot handle compression (slack conditions). When it fails to converge, OrcaFlex automatically falls back to the quick method.

## Key Content

### What the catenary method does and does not include
The catenary method calculates the equilibrium position of the line, but it **ignores** the effects of:
- Bending stiffness of the line
- Torsional stiffness of the line
- End terminations

It also ignores contact forces between the line and other objects in the model.

It **does include** all other effects:
- Weight
- Buoyancy
- Axial elasticity
- Current drag
- Seabed touchdown (with limitations -- see below)
- Friction

### Use as step 1
Because bend stiffness and other effects are not included, the position found is **not, in general, an equilibrium position**. **Full statics** should therefore be performed in step 2, unless you know that the omitted effects are unimportant. Nevertheless, the catenary position is often quite close to the true equilibrium position, especially when bend stiffness is not a major influence.

### Compression and fallback
The catenary algorithm is robust and efficient for most realistic cases, but it **cannot handle cases where the line is in compression**. This is because, when bending stiffness is ignored, compression means the line is slack and there is no unique solution.

The algorithm is iterative: if it fails to converge, OrcaFlex automatically switches to the **quick** method as a fallback.

### Seabed touchdown limitations
The catenary method can allow for seabed touchdown, with the following limitations:

1. Seabed touchdown can only be included at the **bottom end** of the line.
2. Touchdown is only included if the bottom end is on or below the seabed. If the bottom end is above the seabed, even by a small amount, then no touchdown will be modelled and the line may hang below the seabed. This will be corrected if **full statics** is selected for step 2, as the nodes below the seabed will be pushed back up by seabed reaction forces.
3. If the bottom end is below the seabed, the catenary algorithm models touchdown by assuming the line *levels out* at the level of the end. This will result in part of the line being below the seabed, but again this will be corrected by full statics.

## Cross-References
- [[Linestatics.md|Line statics]] -- overall line statics process, step 1 and step 2
- [[Linestatics,Fullstatics.md|Full statics]] -- step 2 method that includes all effects
- [[Linestatics,Quick.md|Quick method]] -- fallback when catenary fails to converge
- [[Linestatics,Whichmethodtouse.md|Which method to use]] -- guidance on selecting the right method
- [[Staticanalysis.md|Static analysis]] -- overall statics analysis
- [[Frictiontheory.md|Friction theory]] -- friction effects included in catenary
- [[Linedata.md]] -- line bottom end definition
- [[Linedata,Statics.md]] -- step 2 statics method setting
