---
title: "Vessel data: Applied loads"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseldata,Appliedloads.htm"
toc_path: "Modelling, data and results|Vessels|Vessel data"
source_hash: "pages/3bfbb5720b822ddeec797d6fcfcb167ca847ade7.html"
topics: ["vessel", "applied loads", "global loads", "local loads", "external loading", "variable data", "external function"]
entities_referenced: ["Vessel"]
concepts_referenced: ["applied loads", "global loads", "local loads", "variable data", "external functions", "primary motion", "static analysis"]
related_pages: ["Vesseldata.md", "Vesseldata,Calculationdata.md", "Variabledata.md", "Pythonappliedloads.md", "Externalfunctions.md"]
last_ingested: "2026-05-05"
---
# Vessel data: Applied loads

## Summary
This page describes the two forms of external applied loads that can be placed on a vessel: **global loads** (which do not rotate with vessel rotation) and **local loads** (which do rotate with the vessel). Both use force and moment components that can be constant, time-varying via variable data or Python, or supplied by an external function. A point of application in vessel coordinates is specified in both cases. Applied loads only affect vessel position/motion when the relevant degrees of freedom are included in the analysis and the primary motion is set to a calculated option.

## Key Content

### Two forms of applied loads
You can choose to include external applied loads on a vessel in two different forms.

### Global loads
You can apply to the vessel **global loads** that do not rotate if the vessel rotates. These are given in terms of components of **applied force** and **applied moment** with respect to global axes. These components can be constant, vary with simulation time (via a tabular variable data source or a Python applied load) or be given by an external function. If the vessel rotates then the loads do not rotate with it.

### Local loads
In addition, you can specify external **local loads** that *do* rotate with the vessel. These are given by the components of **applied force** and **applied moment** with respect to local *vessel* axes. Again these components can be constant, vary with simulation time or be given by an external function. In this case, if the vessel rotates then the loads *do* rotate with it. This form is suitable for modelling thrusters, for example.

### Point of application
In both cases the **point of application** of the load is specified by giving its $x,y,z$ coordinates relative to the *vessel* origin and with respect to *vessel* axes.

**Note:** Applied loads, in each degree of freedom, will only affect vessel static position if that degree of freedom is included in the static analysis, and will only affect the motion if the primary motion is set to one of the calculated options which includes that degree of freedom.

## Cross-References
- [[Vesseldata.md|Vessel data]] — main vessel data form
- [[Vesseldata,Calculationdata.md|Calculation data]] — included effects and primary motion settings
- [Variabledata.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/Variabledata.htm) — tabular variable data source
- [Pythonappliedloads.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/Pythonappliedloads.htm) — Python applied load
- [Externalfunctions.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/Externalfunctions.htm) — external function variable data
