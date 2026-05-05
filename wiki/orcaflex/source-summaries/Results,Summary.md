---
title: "Results: Summary"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Results,Summary.htm"
toc_path: "User interface|Results"
source_hash: "9157ff75c6cb54f4a1eeaecb13036cb3659ba797.html"
topics: [results, summary, spreadsheet, natural periods, explicit integration, time steps]
entities_referenced: ["Line", "Turbine"]
concepts_referenced: ["results summary", "spreadsheet windows", "explicit integration time steps", "natural periods", "abbreviated summary", "object state"]
related_pages: []
last_ingested: "2026-05-05"
---
# Results: Summary

## Summary
This page describes the summary results tables available in OrcaFlex. These spreadsheet windows provide an overview of the current state of any object or the whole model, displaying results either at the static equilibrium position or at the latest calculated time step during a dynamic simulation. For the "all objects" view in statics complete state, the tables include estimates of the shortest natural periods, which are critical for determining appropriate explicit integration time steps.

## Key Content

### Overview
These spreadsheet windows give a summary of the current state of an object or of the whole model. For example, in statics complete state these tables report the state of objects in their static position. If a dynamic time domain simulation is in progress, then they report the state of objects at the latest time calculated.

### Obtaining Summary Results
To obtain one of these results tables:

1. Select the **summary** result type on the select results form.
2. Select the object required. If **all objects** is selected then results for each object in the model are output.
3. Some objects, e.g. lines and turbines, make available an abbreviated set of results tables. Check **report abbreviated summary** to select this option.
4. Click the **show** button.

### Explicit Integration Time Steps
When the model is in statics complete state, the results tables for **all objects** include estimates of the shortest natural periods of objects in the model. These can be used to determine suitable explicit integration time steps. The simulation inner time step should normally be no more than 1/10th of the shortest natural period of the model.

## Cross-References
- Spreadsheets.htm -- spreadsheet windows
- Dynamicanalysis.htm#TimeDomainDynamicAnalysis -- time domain simulation
- Results,Producingresults.htm -- select results form
- Generaldata,Explicitintegration.htm#GeneralTimeSteps -- inner time step
