---
title: "Buoy and vessel statics"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Buoyandvesselstatics.htm"
toc_path: "Theory|Static analysis"
source_hash: "13436cc1fe3c80664bb31fbe7ff27c72881ddde5.html"
topics: ["statics", "buoy", "vessel", "equilibrium", "convergence"]
entities_referenced: ["Buoy", "Vessel", "6DBuoy"]
concepts_referenced: ["static-analysis", "equilibrium", "buoy-statics", "vessel-statics", "convergence"]
related_pages: ["Staticanalysis.md", "Generaldata,Statics.md"]
last_ingested: "2026-05-05"
---
# Buoy and vessel statics

## Summary
This page describes how OrcaFlex handles buoys and vessels during the static analysis. Each buoy and vessel is either included in or excluded from the static analysis based on a per-object setting. For included objects, OrcaFlex finds their equilibrium position using an iterative procedure. The page provides guidance on obtaining convergence and highlights controls available including a global setting and the ability to include only translational DOFs for 6D buoys.

## Key Content

### Inclusion in static analysis
Each buoy and vessel is either included in or excluded from the static analysis, according to the value of **included in static analysis** for each object.

> **Notes:**
> - You can also use **buoy degrees of freedom included in static analysis**, on the general data form, to include or exclude all buoys with a single setting.
> - For 6D buoys, you can include only the translational degrees of freedom (X,Y,Z) and exclude the rotational degrees of freedom. This is sometimes useful as an aid to convergence.

### Excluded objects
If a buoy is excluded from the static analysis, then when the static analysis is performed OrcaFlex will simply place the buoy in the initial position given on the buoy data form. This will not, in general, be the equilibrium position. Vessels, similarly, are placed in their initial position if excluded from statics.

### Included objects
For buoys and vessels that are included in the static analysis, the static analysis finds their equilibrium position using an iterative procedure.

### Convergence guidance
This iterative procedure usually converges successfully, but in some cases can experience difficulties. For ease of convergence, you should try to give good estimates of the true equilibrium positions for the buoy and vessel initial positions. You can often obtain these by running static analyses of a simplified model, and then using the resulting positions as the initial positions in the original, more complex model. The **use calculated positions** command can be used to automate this procedure.

> **Note:** As a visual aid to help you follow a static analysis, the out-of-balance forces on buoys and vessels can be drawn on the 3D view.

## Cross-References
- [[Staticanalysis.md|Static analysis]] -- overall static analysis process
- [[Generaldata,Statics.md|General data: Statics]] -- global statics settings including buoy DOFs included
- [[6Dbuoys,Commondata.md|6D Buoys: Common data]] -- 6D buoy degrees of freedom in analysis
- [[Modelmenu.md|Model menu]] -- use calculated positions command
- [[Preferences.md]] -- drawing out-of-balance forces
