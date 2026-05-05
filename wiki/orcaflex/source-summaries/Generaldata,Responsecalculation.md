---
title: "General data: Response calculation"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Generaldata,Responsecalculation.htm"
toc_path: "Modelling, data and results|General data"
source_hash: "ec28a3a0d999b56a8e3c696898c92bbaef89f614.html"
topics: [response-calculation, spectral-response-analysis, simulation-period, wave-type]
entities_referenced: []
concepts_referenced: [spectral-response-analysis, simulation-period, simulation-time, wave-type, response-calculation]
related_pages: []
last_ingested: "2026-05-05"
---
# General data: Response calculation

## Summary
This page covers the simulation period used for response calculations, a short setting that defines which part of the simulation is to be used in spectral response analysis. The period is specified by from and to simulation times, with ~ defaults to time 0 and end of simulation respectively. This data is only available when the response calculation wave type is selected.

## Key Content

### Simulation period used for response calculations
These data items define which part of the simulation is to be used in spectral response analysis.

This period is specified by giving **from** and **to** simulation times. A value of ~ for the **from** time is interpreted as simulation time 0. A value of ~ for the **to** time is taken to mean the simulation time at the end of the simulation. These are the default values and in most cases are the values which you should use.

> **Note:** These data items are only available when you have selected the response calculation wave type.

## Cross-References
- Spectral response analysis
- Simulation times
- Wave data (response calculation wave type)
