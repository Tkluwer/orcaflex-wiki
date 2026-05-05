---
title: "Line results"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Lineresults.htm"
toc_path: "Modelling, data and results|Lines|Line results"
source_hash: "8da83d651bebc176bc45af83ec17d27283d424a7.html"
topics: ["line results", "position specification", "result categories", "arc length", "result points", "clearance", "cross-section", "line feeding", "touchdown"]
entities_referenced: ["Line"]
concepts_referenced: ["result-categories", "result-points", "reference-arc-length", "actual-arc-length", "touchdown-point", "cross-section-polar-coordinates", "clearance-results", "line-feeding", "inactive-line", "finite-element-representation", "analytic-catenary-representation"]
related_pages: ["Lines.md", "Linedata.md", "Lineresults,Positions.md", "Lineresults,Motions.md", "Lineresults,Angles.md", "Lineresults,Forces.md", "Lineresults,Moments.md", "Lineresults,Contact.md", "Lineresults,Stressstrain.md", "Lineresults,Codechecks.md", "Lineresults,Fluidloads.md", "Lineresults,Endloads.md", "Lineresults,Analyticcatenary.md", "Lines,Analyticcatenary.md", "Linetheory,Overview.md", "Linetheory,Pipestresscalculation.md", "Modellinglinefeeding.md", "Results,Producingresults.md", "Results,TimehistoryandXYgraphs.md", "Results,Rangegraphs.md"]
last_ingested: "2026-05-05"
---
# Line Results

## Summary
The Line results page describes the full set of output results available from static and dynamic analyses of line objects in OrcaFlex. Results are grouped into eleven categories (positions, motions, angles, forces, moments, contact, pipe stress/strain, code checks, fluid loads, end loads, and user-defined) and are accessed through the results selection form. Users specify the location on the line via arc length or node number, with special rows dedicated to end A, end B, and the touchdown point. For certain variables, polar coordinates within the cross-section must also be specified. The page explains how OrcaFlex maps requested arc lengths to actual result points (nodes, mid-segment points, or line ends) and covers the additional complexity introduced by line feeding and partially inactive lines.

## Key Content

### Selecting Which Categories of Line Results Are Shown
There are a large number of line results available on the results selection form, so they are grouped into the following categories:

1. **Positions**
2. **Motions**
3. **Angles**
4. **Forces**
5. **Moments**
6. **Contact**
7. **Pipe stress / strain**
8. **Code checks**
9. **Fluid loads**
10. **End loads**
11. **User defined**

To ease results selection the **show** controls on the results form allow you to choose which of these categories of variables are shown in the **variable** list. You can get the full list of available variables by simply selecting all the categories, but there will usually be several categories of variable that you do not currently need, in which case de-selecting them reduces the displayed list of variables to a more manageable size.

For lines that use the analytic catenary representation, only a limited number of these results are available, as well as a few additional results that are not applicable to the finite element representation.

### Specifying the Position on the Line
For line results you need to specify the position on the line at which you want results reported. This is done by setting the entries in the **position** table on the results form. You are then offered the available **variables** for the point in the currently-selected row.

Each row in the table defines one point on the line. There are multiple rows in the table, so you can set up rows specifying a number of different points of interest and then easily switch between them by selecting the row of interest. In a row that you do not want to use you can set the node or arc length to '~', meaning 'unspecified'.

Three rows in the table are dedicated to special arc lengths on the line:

1. The first and last rows in the **position** table are dedicated to the line ends, **end A** and **end B**.
2. The next to last row in the table is dedicated to the **touchdown** point. This is defined to be the first node on the seabed (starting from the top end). If the result selected is a segment result (i.e. is available only at mid-segment points and not at nodes) then the value reported for the touchdown point is the mid-segment value in the segment that *precedes* the touchdown node. When there are no nodes on the seabed then the result is reported as N/A (not available) and the graph shows no value.

### Arc Length and Node
The **arc length** value specifies how far along the line the result point is, measured from zero at end A of the full line as defined on the structure page of the line data form. If you set the arc length in the **position** table, then the adjacent value in the **node** column is set to the number of the node whose reference arc length is nearest to the value specified.

Alternatively, you can set the **node** value in the table to the number of a node on the line, and the adjacent arc length value will be given the reference arc length corresponding to that node. The node number must be in the range $1$ (the node at end A) to $N{+}1$ (the node at end B), where $N$ is the total number of segments in the line.

> **Note:** The actual arc length for which line results are reported may not be exactly the specified arc length. OrcaFlex reports results for the nearest appropriate result point. See result points below.

### Radial Position and Theta
For some variables (e.g. stress components) you must also specify the position of the result point within the cross section through the specified arc length. Whenever one of these variables is selected in the **variables** list, extra columns become visible in the **position** table. These extra columns specify the polar coordinates $(r, \theta)$ of the point within the cross section; see the pipe stress calculation diagram for a definition.

The radial position is determined by the **location** which may be one of **inner**, **outer**, **mid** and **specified**. These correspond to a radius $r$ based on stress diameters as follows:

1. **Inner**: $r = \frac12 I\!D_\textrm{stress}$
2. **Outer**: $r = \frac12 O\!D_\textrm{stress}$
3. **Mid**: $r = \frac12 (I\!D_\textrm{stress} + O\!D_\textrm{stress})$
4. **Specified**: $r = \textrm{user-specified value}$

### Clearance Results
Clearance results can be reported either as clearances from this line to all other lines or from this line to a specified other line, according to the choice you make under **clearances are reported as clearances from**.

### Result Points
OrcaFlex lines use a discretised model and so results are only available at nodes, mid-segment points and line ends; these points are called **result points**. The available result points depend on which result you request -- some results are only available at nodes, some only at mid-segment points and some at mid-segment and line end points. The available result points are documented in the description of each result.

When you ask for a result at a particular arc length, OrcaFlex gives the value for the **nearest appropriate** result point, by which we mean that OrcaFlex considers the available result points that are in the same segment as the arc length you specified and, from these, chooses the one that is nearest to that arc length. If you use an arc length exactly at the boundary of two segments, OrcaFlex uses the segment that starts at that arc length.

OrcaFlex always labels results with the actual arc length of the result point to which they apply, so you can check that you are getting results at the result point you expect.

### Special Considerations for Line Feeding or Partly Inactive Lines
If a line uses line feeding or is partly inactive, this introduces extra complexity when defining result points. The arc lengths specified in the position table are technically reference arc lengths, which are invariant labels ascribed to the nodes; usually, there is no distinction between reference arc length and actual arc length, so the two can be used interchangeably and are generally just referred to as the arc length. When a line uses line feeding or is partly inactive, however, we must be more precise in the meaning of arc length. In this case, asking for results at, e.g. arc length 50m, will give the results at the node whose *reference* arc length is closest to 50m along the full line. The *actual* arc length of this node might not necessarily be 50m, and could even vary with time.

When line feeding is in use, then it is possible for certain nodes to become inactive for part or all of the simulation. If this happens, then it will not be possible to extract time history or XY graph results at such times, although the results at other times will still be available. Another complication is that a node's actual arc length on the full line can vary with time. If this happens, then you can still access time history and XY graph results for that node at such times, but you should be aware that some or all of the results given will be for arc lengths which are not stationary on the full line. The periods in which a node's actual arc length varies will, however, usually be short-lived and confined to the times that the node is at, or next to, a feeding line end.

Selecting the first and last rows in the positions table -- those that are dedicated to the line ends, end A and end B -- gives special behaviour for lines that use line feeding or are partly inactive. In this case, time history or XY graph results are given for the **instantaneous** active end node which, over time, moves along the full line. As line is paid out or hauled in, not only does this node's actual arc length vary, but the active end node itself may change; the results will always be given for whichever node is at the active line end as the simulation progresses.

Range graph behaviour is also more complicated for lines that use line feeding or are partly inactive. See the range graphs topic for more information on this.

## Cross-References
- [[Lines.md|Lines]] -- overview of the Line entity
- [[Linedata.md|Line data]] -- line input data form
- Lineresults,Positions.htm -- position results (not yet ingested)
- Lineresults,Motions.htm -- motion results (not yet ingested)
- Lineresults,Angles.htm -- angle results (not yet ingested)
- Lineresults,Forces.htm -- force results (not yet ingested)
- Lineresults,Moments.htm -- moment results (not yet ingested)
- Lineresults,Contact.htm -- contact and clearance results (not yet ingested)
- Lineresults,Stressstrain.htm -- pipe stress/strain results (not yet ingested)
- Lineresults,Codechecks.htm -- code check results (not yet ingested)
- Lineresults,Fluidloads.htm -- fluid load results (not yet ingested)
- Lineresults,Endloads.htm -- end load results (not yet ingested)
- Lineresults,Analyticcatenary.htm -- results for analytic catenary lines (not yet ingested)
- Lines,Analyticcatenary.htm -- analytic catenary representation (not yet ingested)
- Linetheory,Overview.htm -- finite element line theory overview (not yet ingested)
- Linetheory,Pipestresscalculation.htm -- pipe stress calculation diagram (not yet ingested)
- Modellinglinefeeding.htm -- line feeding concept (not yet ingested)
- Results,Producingresults.htm -- results selection form (not yet ingested)
- Results,TimehistoryandXYgraphs.htm -- time history and XY graph results (not yet ingested)
- Results,Rangegraphs.htm -- range graph results and line feeding behaviour (not yet ingested)
- Generaldata,Userdefinedresults.htm -- user defined results (not yet ingested)
- Linedata,Structure.htm -- line structure page (not yet ingested)
- Modalanalysis,Dataandresults.htm -- modal analysis results (not yet ingested)
- Fatigueanalysis,Introduction.htm -- fatigue analysis results (not yet ingested)
