---
title: "General data: Reset"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Generaldata,Reset.htm"
toc_path: "Modelling, data and results|General data"
source_hash: "a7f2cfb1b16dd5439f91e15e942c03be06a264ad.html"
topics: [reset-state, line-drawing, analytic-catenary, quick-statics, 3d-view, model-state]
entities_referenced: [Line]
concepts_referenced: [reset-state, analytic-catenary, quick-statics, line-drawing, model-states, seabed-contact, buoyancy, mid-line-connections, inactive-line]
related_pages: ["Generaldata.md"]
last_ingested: "2026-05-05"
---
# General data: Reset

## Summary
This page describes the line reset representation setting, which controls how Line objects are drawn on the 3D view when the model is in its reset state (i.e. before the model has been run). Two options are available: analytic catenary (which accounts for seabed contact and buoyancy) and quick (a crude approximation). This setting affects visualisation only and does not influence the simulation.

## Key Content

### Line reset representation
Specifies how OrcaFlex draws line objects when the model is in its reset state. This determines how lines appear on the 3D view before the model has been run. These are the available settings:

1. **Analytic catenary** invokes the analytic catenary solver to determine the shape of each line, allowing you to include effects such as seabed contact or buoyancy that are not accounted for by the **quick** method. If no analytic catenary solution can be found, then the **quick** method will be used instead. **Quick** statics will also be used for any lines with features that are incompatible with the analytic catenary solver, such as mid-line connections and inactive line.

2. **Quick** applies the quick statics method to calculate the shape of the line. This will result in a crude approximation that does not account for effects such as seabed contact or buoyancy.

> **Note:** The choice you make here does not affect the OrcaFlex simulation in any way. It simply governs the way in which lines are drawn before the calculation starts.

## Cross-References
- [[Generaldata.md|General data]]
- Analytic catenary (Lines)
- Quick statics (Line statics)
- Model states (reset state)
- Mid-line connections (Line data)
- Inactive line (Modelling line feeding)
