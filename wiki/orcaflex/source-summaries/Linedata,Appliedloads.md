---
title: "Line data: Applied loads"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linedata,Appliedloads.htm"
toc_path: "Modelling, data and results|Lines|Line data"
source_hash: "56105af90c1e9ebca0535ee076b8743e0ba19545.html"
topics: ["line", "applied-loads", "forces", "moments", "external-loads", "linedata"]
entities_referenced: ["Line"]
concepts_referenced: ["applied-load", "applied-force", "applied-moment", "global-axes", "local-axes", "node-axes", "reference-arc-length", "variable-data-source", "python-applied-loads", "external-function", "torsion", "line-feeding", "inactive-line"]
related_pages: ["Linedata.md", "Lineresults,Positions.md", "Modellinglinefeeding.md", "Variabledata.md", "Pythonappliedloads.md", "Externalfunctions.md", "Dynamicanalysis.md"]
last_ingested: "2026-05-05"
---
# Line data: Applied loads

## Summary
This page documents the applied loads data for OrcaFlex lines, which allow users to define external forces and moments at multiple points along a line. Applied loads are positioned by arc length coordinates (x and y relative to node axes, z as arc length measured from end A or end B) and can be specified with respect to global axes or local node axes. Each force/moment component can be constant, vary with simulation time via tabular variable data or Python applied loads, or be sourced from an external function. The page notes that applied moments are only effective when torsion is included on the line.

## Key Content

### Position, z Relative To
The $x$, $y$ and $z$ coordinates define the point of application of the applied load. The $z$-coordinate represents the arc length at which the load is to be applied, measured relative to either end A or end B, as specified. The $x$ and $y$ coordinates are relative to node axes. The load is applied at the node whose [reference arc length](Lineresults,Positions.htm#ReferenceArclength) is closest to the specified $z$-coordinate.

**Warning:** If a line uses [line feeding](Modellinglinefeeding.htm) or is partly [inactive](Modellinglinefeeding.htm#Inactive), then the [actual arc length](Lineresults,Positions.htm#ActualArclength) at which the applied load acts may vary as the designated node approaches a line end at which feeding occurs. A warning will be reported if this is the case.

When [torsion is not included](Linedata.htm#IncludeTorsion), the $x$ and $y$ coordinates take the value zero and are not editable.

### Node Arc Length
The [reference arc length](Lineresults,Positions.htm#ReferenceArclength) of the node where the load is applied.

### Load Type
The loads are applied either with respect to **global** axes, or with respect to **local** node axes, according to the selected load type.

### Applied Force, Applied Moment
The components of the applied loads. Each of these components may be constant, vary with [simulation time](Dynamicanalysis.htm#TimeOrigins) (via a [tabular variable data source](Variabledata.htm#TabularVariableData) or a [Python applied load](Pythonappliedloads.htm)) or be given by an [external function](Externalfunctions.htm#ExternalFunctionVariableData).

If [torsion is not included](Linedata.htm#IncludeTorsion), any applied moments are ignored since the line cannot respond to them. In order to model the response to applied moments, you must [include torsion](Linedata.htm#IncludeTorsion).

## Cross-References
- [[Linedata.md|Line data]] -- parent page; torsion inclusion
- [[Lineresults,Positions.md|Line results: Positions]] -- reference arc length and actual arc length
- [[Modellinglinefeeding.md|Modelling line feeding]] -- line feeding and inactive lines
- [[Variabledata.md|Variable data]] -- tabular variable data source
- [[Pythonappliedloads.md|Python applied loads]] -- Python-based applied loads
- [[Externalfunctions.md|External functions]] -- external function variable data
- [[Dynamicanalysis.md|Dynamic analysis]] -- simulation time origins
