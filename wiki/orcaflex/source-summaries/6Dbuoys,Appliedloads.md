---
title: "6D buoys: Applied loads"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/6Dbuoys,Appliedloads.htm"
toc_path: "Modelling, data and results|6D buoys"
source_hash: "12fbff72c13eeb006449eec603b3ddeac16c249e.html"
topics: [6d-buoys, applied-loads, external-loads, global-loads, local-loads, variable-data, python-applied-loads, external-functions]
entities_referenced: ["6D Buoy"]
concepts_referenced: ["global-loads", "local-loads", "applied-force", "applied-moment", "variable-data", "tabular-variable-data", "python-applied-loads", "external-functions", "simulation-time", "buoy-origin", "buoy-axes", "thruster-modelling"]
related_pages: ["6Dbuoys.md", "6Dbuoys,Commondata.md", "Dynamicanalysis.md", "Variabledata.md", "Pythonappliedloads.md", "Externalfunctions.md"]
last_ingested: "2026-05-05"
---
# 6D buoys: Applied loads

## Summary
This page describes how to apply external loads to a 6D buoy. Two types of loads are available: global loads (fixed relative to global axes, not rotating with the buoy) and local loads (fixed relative to buoy axes, rotating with the buoy). Both can be constant, time-varying through tabular variable data or Python applied loads, or driven by external functions. The point of application for both is specified relative to the buoy origin in buoy axes.

## Key Content

### Global loads

You can apply to the buoy external **global loads**, which are given by their components of applied force and applied moment, with respect to global axes. These components can be constant, vary with simulation time (via a tabular variable data source or a Python applied load) or be given by an external function. If the buoy rotates then the loads (which are with respect to *global* axes) do not rotate with it.

### Local loads

You can also apply external **local loads** that *do* rotate with the buoy. These are specified by the components of applied force and applied moment with respect to *buoy* axes. Again, these components may be constant, vary with simulation time or be given by an external function. If the buoy rotates then these loads *do* rotate with it, making them suitable for modelling thrusters, for example.

### Point of application

In both cases the point of application of the load is specified by giving its $(x,y,z)$ coordinates relative to the *buoy* origin and with respect to *buoy* axes.

## Cross-References

- [[Dynamicanalysis.md|Dynamic analysis]] -- for simulation time origins
- [[Variabledata.md|Variable data]] -- for tabular variable data source specification
- [[Pythonappliedloads.md|Python applied loads]] -- Python-based load specification
- [[Externalfunctions.md|External functions]] -- external function variable data
- [[6Dbuoys.md|6D buoys]] -- parent topic
- [[6Dbuoys,Commondata.md|Common data]] -- shared 6D buoy data
