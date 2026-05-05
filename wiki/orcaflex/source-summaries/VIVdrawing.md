---
title: "VIV drawing"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/VIVdrawing.htm"
toc_path: "VIV analysis|Time domain models"
source_hash: "62290298433df258e48d850e54a8a889f8ca0db8.html"
topics: ["VIV", "time-domain", "drawing", "3D-view", "vortex-tracking", "visualization"]
entities_referenced: ["Line"]
concepts_referenced: ["VIV", "VIV-drawing", "3D-view", "vortex-force", "vortices", "vortex-sheets", "stagnation-point", "separation-point", "wake-line", "arc-length-interval"]
related_pages: ["VIVanalysis.md", "Timedomainmodels.md", "Vortextrackingmodels.md", "Vortextracking(1)model.md", "Vortextrackingmodels,Dataandresults.md", "Linedata,Drawing.md", "3Dviews.md", "Lineresults,Forces.md"]
last_ingested: "2026-05-05"
---
# VIV drawing

## Summary
This page describes how VIV details are drawn on the OrcaFlex 3D view when using time domain VIV models. Users can control which nodes have VIV detail drawn by specifying arc length intervals. The page details what is drawn for each model type: vortex force vectors (all time domain models) and additional vortex-related details for the vortex tracking models, including nodes drawn as discs with stagnation and separation points, positive and negative vortices as circles proportional to strength, vortex sheet centrelines, and the wake line. Drawing controls include pen style and colour settings, with the number of vortices drawn limited by the maximum number of vortices logged setting.

## Key Content

When using the time domain VIV models, you can control how various aspects of VIV are drawn on the 3D view through the VIV drawing data on the line data form.

### Arc Length Intervals
You can control which nodes have VIV detail drawn, by specifying one or more **arc length intervals**. An arc length interval specifies a contiguous length of line **from** one arc length **to** another. The VIV details (see below) are drawn for all nodes whose arc lengths fall in the specified intervals. For convenience, ~ in the **from** column denotes end A of the line, and ~ in the **to** column end B.

For example, to view the detail for one node only, give one arc length interval with **from** and **to** values equal to the arc length of that node. Or to view the detail for the whole line again give just one arc length interval, this time with **from** and **to** values both '~'.

### What Is Drawn
The following VIV details are drawn for all nodes in the specified arc length intervals.

For all the time domain VIV models, the vortex force is drawn as a line radiating from the disc centre in the direction of the vortex force. The line length is scaled so that a vortex force equal to the standard Morison drag force with $C\urm{D}{=}1$ in a relative velocity of 1 m/s, is represented by a line 1 disc radius long (i.e. just reaching the edge of the disc).

For the vortex tracking models only, and only if the maximum number of vortices logged is greater than zero, then the following extra details are drawn:

1. The node is drawn as a disc (even if you have not selected nodes drawn as discs) and the stagnation and separation points are drawn on the edge of the disc.
2. The positive and negative vortices are drawn as circles whose areas are proportional to the vortex strengths. The constant of proportionality can be controlled by setting **area per unit strength**.
3. The centrelines of the positive and negative vortex sheets, and the wake line, are drawn.

> **Note:** The vortices and sheet centrelines drawn are limited by the maximum number of vortices logged.

For all these items you can control the pen used for drawing. With the vortex tracking models, for example, this allows you to suppress (by setting the pen style to clear) or downplay (by choosing a suitable colour) individual aspects of the detail.

## Cross-References
- [[VIVanalysis.md|VIV analysis]] -- parent topic for VIV models
- [[Timedomainmodels.md|Time domain models]] -- all time domain VIV models
- [[Vortextrackingmodels.md|Vortex tracking models]] -- vortex tracking model overview
- [[Vortextracking(1)model.md|Vortex tracking (1) model]] -- wake line for model 1
- [[Vortextrackingmodels,Dataandresults.md|Vortex tracking models: Data and results]] -- maximum number of vortices logged
- [[Linedata,Drawing.md|Line data: Drawing]] -- nodes drawn as discs setting
- [[3Dviews.md|3D views]] -- the 3D view where VIV drawing is displayed
- [[Lineresults,Forces.md|Line results: Forces]] -- vortex force results
