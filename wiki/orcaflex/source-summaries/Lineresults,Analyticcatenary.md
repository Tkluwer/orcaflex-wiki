---
title: "Line results: Analytic catenary"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Lineresults,Analyticcatenary.htm"
toc_path: "Modelling, data and results|Lines|Line results"
source_hash: "336f7585ed0b807169c2cdc07bbc257c8de9a1d2.html"
topics: ["line", "analytic catenary", "results", "positions", "forces", "angles", "end loads"]
entities_referenced: ["Line"]
concepts_referenced: ["analytic catenary", "solution grid", "fairlead", "touchdown point", "effective tension", "horizontal tension", "layback", "declination", "end force", "global axes", "local axes", "line end axes"]
related_pages: ["Lines,Analyticcatenary.md", "Linedata,Analyticcatenary.md", "Lineresults.md", "Lineresults,Positions.md", "Lineresults,Forces.md", "Lineresults,Endloads.md", "Lineresults,Angles.md", "Linetheory,Analyticcatenary.md", "Linedata,Structure.md"]
last_ingested: "2026-05-05"
---
# Line results: Analytic catenary

## Summary
This page documents the results available specifically for lines using the analytic catenary representation. Unlike finite element lines, analytic catenary lines are not discretised into nodes during calculation, but node and segment notions are retained for results definition. Results are defined continuously at all arc lengths (not just nodes). The page covers Positions (X, Y, Z, layback, arc length, fairlead vertical offset), Angles (declination), Forces (effective tension, horizontal tension at first suspended point, vertical/horizontal tension components), and End Loads (end force with components in global, local, and end axes).

## Key Content

For lines that use the analytic catenary representation, only a subset of the usual line results are available, as well as a few special results that are unique to analytic catenary lines.

Unlike lines that use the finite element representation, lines that use the analytic catenary representation are not discretised into nodes and segments during the calculation. However, these notions of nodes and segments are still useful when defining results and -- in this context only -- the data on the line structure page has relevance for analytic catenary lines. In particular, requesting a result at a given node will return values at the arc length at which that node is defined. However, unlike in the finite element representation, the analytic catenary results for a line are defined at all arc lengths, not just those pertaining to a particular node or segment. It is therefore possible to interrogate the line for its results along a continuum of arc lengths.

### Positions

#### X, Y and Z
The global coordinates of the point on the line at the selected arc length.

#### Layback
The horizontal component of distance between the point on the line at the selected arc length and the touchdown point.

#### Arc length
The arc length from end A to the selected point. This is generally only useful for the touchdown point, since for other points it is constant. For the touchdown point it gives the arc length from end A to the first point on the seabed, or zero if there is no touchdown.

#### Fairlead vertical offset
The vertical displacement of the fairlead from its position in reset state. This quantity is defined analogously to the fairlead vertical offset steps that are used to specify the analytic catenary solution grid and can provide a useful cross-check of the solutions.

### Angles

#### Declination
The angle that the axis of the line makes to the vertical at the given arc length, reported in degrees.

### Forces

#### Effective tension
The tension in the line at the given arc length.

#### Horizontal tension at first suspended point
The horizontal component of the tension at the nearest point to the bottom end of the line that does not lie on the seabed. This quantity is defined analogously to the horizontal tension steps that are used to specify the analytic catenary solution grid and can provide a useful cross-check of the solutions.

#### Vertical component of tension
The vertical component of tension at the given arc length.

#### Horizontal component of tension
The horizontal component of tension at the given arc length.

### End loads

#### End force, End GX/GY/GZ force, End Lx/Ly/Lz force, End Ex/Ey/Ez force
These results report the magnitude of the end force and its components in the following directions:

1. The directions of the global axes $\GXYZ$.
2. The directions of the local axes $\Lxyz$ of the parent object to which the line end is connected. For example, if the line end is connected to a vessel, the $\Lxyz$ axes are the directions of the vessel axes.
3. The directions of the line end axes $\Exyz$.

## Cross-References
- [[Lines,Analyticcatenary.md|Lines: Analytic catenary]] -- overview of the analytic catenary representation
- [[Linedata,Analyticcatenary.md|Line data: Analytic catenary]] -- solution grid data
- [[Lineresults.md|Line results]] -- overview of line results
- [[Lineresults,Positions.md|Line results: Positions]] -- positions results for FE lines
- [[Lineresults,Forces.md|Line results: Forces]] -- forces results for FE lines
- [[Lineresults,Endloads.md|Line results: End loads]] -- end load results for FE lines
- [[Lineresults,Angles.md|Line results: Angles]] -- angles results for FE lines
- [[Linetheory,Analyticcatenary.md|Line theory: Analytic catenary]] -- theory behind the solution
- [[Linedata,Structure.md|Line data: Structure]] -- line structure page (relevant for node arc lengths)
