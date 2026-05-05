---
title: "Line data: Analytic catenary"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linedata,Analyticcatenary.htm"
toc_path: "Modelling, data and results|Lines|Line data"
source_hash: "7082517207bb9e423339947ef691345a4930e1be.html"
topics: ["line", "analytic catenary", "solution grid", "line data", "mooring"]
entities_referenced: ["Line"]
concepts_referenced: ["analytic catenary", "solution grid", "horizontal tension", "fairlead vertical offset", "effective seabed", "quasi-dynamic mooring analysis"]
related_pages: ["Lines,Analyticcatenary.md", "Linetheory,Analyticcatenary.md", "Lineresults,Analyticcatenary.md", "Linedata,Endconnections.md"]
last_ingested: "2026-05-05"
---
# Line data: Analytic catenary

## Summary
This page documents the data inputs for the analytic catenary solution grid on a line data form. For a line using the analytic catenary representation, these data define the two-dimensional solution grid that OrcaFlex uses to interpolate forces at the fairlead based on position. The page covers horizontal tension steps, fairlead vertical offset steps, tolerance, the View Curves visualisation button, and seabed slope configuration.

## Key Content

### Solution grid
For a line which uses the analytic catenary representation, these data define the associated solution grid for the top end of the line.

#### Horizontal tension steps
These are the horizontal tension values of the solution grid. More precisely, each value specifies the horizontal component of the line tension at the closest point to the bottom end which does not lie on the seabed.

These tension values are generated at **step count** steps between the **from** and **to** values, spaced in a geometric progression. If the step count is zero, then only the from value is used.

#### Fairlead vertical offset steps
The fairlead vertical offset values of the solution grid. Each value specifies the vertical displacement of the top end of the line above/below its position in reset state.

Again, these values are generated at **step count** steps between the **from** and **to** values, but this time equally-spaced in an arithmetic progression. And again, if the step count is zero, then only the from value is used.

#### Tolerance
The relative tolerance to which the analytic catenary solution at each grid point will be computed.

#### View curves
The view curves button opens a graph window which allows you to select and view the analytic catenary solutions for any of the grid points.

### Seabed slope
The slope of the effective flat seabed assumed for the purposes of solving the analytic catenary problem. Setting this data to ~ instructs OrcaFlex to use the slope of the seabed beneath the anchor in the direction that points from the anchor to the fairlead. This is inferred from the positions of the line ends when the model is in reset state.

## Cross-References
- [[Lines,Analyticcatenary.md|Lines: Analytic catenary]] -- overview of the analytic catenary representation
- [[Linetheory,Analyticcatenary.md|Line theory: Analytic catenary]] -- theory behind the analytic catenary solution
- [[Lineresults,Analyticcatenary.md|Line results: Analytic catenary]] -- results for analytic catenary lines
- [[Linedata,Endconnections.md|Line data: End connections]] -- end position data used to infer seabed slope
