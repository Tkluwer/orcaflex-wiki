---
title: "Line results: Positions"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Lineresults,Positions.htm"
toc_path: "Modelling, data and results|Lines|Line results"
source_hash: "b1a718a4a6465c5dc126f1e0fc390be7db399133.html"
topics: ["line", "results", "positions", "arc-length", "layback", "VIV", "line-feeding", "linerresults"]
entities_referenced: ["Line"]
concepts_referenced: ["node-position", "global-coordinates", "dynamic-position", "static-position", "layback", "touchdown-point", "VIV-offset", "transverse-VIV", "A-over-D", "arc-length", "expansion-factor", "line-feeding", "reference-arc-length", "actual-arc-length", "active-arc-length", "segment-unstretched-length", "inactive-line"]
related_pages: ["Lineresults.md", "Linedata,Structure.md", "Timedomainmodels.md", "Modellinglinefeeding.md", "Linedata,Feeding.md", "3Dviews.md", "Coordinatesystems.md"]
last_ingested: "2026-05-05"
---
# Line results: Positions

## Summary
This page documents the position-related results available for OrcaFlex lines. It covers: global node coordinates (X, Y, Z), dynamic position (relative to static position), layback (horizontal distance to touchdown point), transverse VIV offset and estimated A/D ratio (for time domain VIV models), arc length (from end A to selected point), and expansion factor. A dedicated section covers line feeding results: segment unstretched length, reference arc length (constant label used for discretisation-independent referencing), actual arc length (instantaneous, reflecting line growth/shrinkage due to feeding), and active arc length (relative to the currently active portion of the line).

## Key Content

### X, Y and Z
Available at nodes. The global coordinates of the selected node.

### Dynamic x, Dynamic y and Dynamic z
Available at nodes. The position of the node, relative to the static position of the node, and with respect to the static orientation of the node. By static position and static orientation we mean the position and orientation in the model's static state. So, if $\vec{p}_\textrm{inst}$ is the instantaneous position, and $\vec{p}_\textrm{static}$ is the static position, then these results report the components of $\vec{p}_\textrm{inst} - \vec{p}_\textrm{static}$ with respect to the node's static axis directions.

### Layback
Available at nodes. The horizontal component of distance between the selected node and the [touchdown point](Lineresults.htm#LineResultsSpecifyingPosition).

Layback is not defined (N/A) if there is no touchdown point, that is if there are no nodes on the seabed. Likewise, if the selected node is beyond the touchdown point, then layback is not defined.

### Transverse VIV Offset
Available only at nodes that use one of the [time domain VIV models](Timedomainmodels.htm). This is the node's offset from the [non-VIV node position](Timedomainmodels.htm#VIVFilterPeriod), in the [transverse VIV direction](Timedomainmodels.htm#VIVDirections).

### Estimated Transverse A/D
Available only at nodes that use one of the [time domain VIV models](Timedomainmodels.htm). The amplitude of the oscillation in the [transverse VIV direction](Timedomainmodels.htm#VIVDirections) divided by the node's [VIV diameter](Timedomainmodels.htm#TimeDomainModelsVIVDiameter).

### Arc Length
Available at nodes. The arc length from end A to the selected point. This is generally only useful for the [touchdown point](Lineresults.htm#LineResultsSpecifyingPosition), since for other points it is constant. For the touchdown point it gives the arc length from end A to the first node on the seabed, or N/A (not available) if there is no touchdown.

**Notes:** This result is not available for lines that use [line feeding](Modellinglinefeeding.htm) or are partly [inactive](Modellinglinefeeding.htm#Inactive). For such lines, it is superseded by a set of more specific [line feeding](#line-feeding-results) results.

### Expansion Factor
Available at mid-segments. The [expansion factor](Linedata,Structure.htm#LineExpansionFactor) of the selected segment.

## Line Feeding Results

These results are only available for lines that use [line feeding](Modellinglinefeeding.htm) or are partly [inactive](Modellinglinefeeding.htm#Inactive).

### Segment Unstretched Length
The instantaneous length of the line segment. Most segments have an unstretched length that is equal to their [reference unstretched length](Modellinglinefeeding.htm#NodeArcLengths), but segments near a feeding line end may be smaller (or occasionally slightly larger) than their reference lengths as line is paid out or hauled in.

### Reference Arc Length
The reference arc length of the node as defined on the [structure](Linedata,Structure.htm) page of the line data form. This value remains constant for all nodes whilst they are active, and merely serves as a label for purposes of referencing points on a line in a discretisation-independent manner (e.g. when requesting results).

### Actual Arc Length
The instantaneous arc length of the node reported relative to end A of the full line defined on the [structure](Linedata,Structure.htm) page. This reflects how the line grows and shrinks as line is paid out or hauled in. For a node that is at end A or end B of the [active line](Modellinglinefeeding.htm) at the start of the simulation, this result will take a value equal to the corresponding user-specified [initial arc length](Linedata,Feeding.htm#InitialArclength) value defined on the [feeding](Linedata,Feeding.htm) page of the line data form. The actual arc length is used to keep track of where the active line nodes sit relative to the full limiting line.

### Active Arc Length
The instantaneous arc length of the node relative to end A of the active line. This result only depends upon the portion of the line that is active -- and therefore visible in the [3D view](3Dviews.htm) -- at the given instant. It will always be equal to zero at end A of the active line.

**Notes:** The [reference arc length](#reference-arc-length), [actual arc length](#actual-arc-length) and [active arc length](#active-arc-length) are all equivalent to the standard concept of [arc length](#arc-length) for lines that do not use [line feeding](Modellinglinefeeding.htm) and are not partly or wholly [inactive](Modellinglinefeeding.htm#Inactive).

## Cross-References
- [[Lineresults.md|Line results]] -- parent page; specifying result position
- [[Linedata,Structure.md|Line data: Structure]] -- structure page defines reference arc length
- [[Timedomainmodels.md|Time domain models]] -- VIV models, directions, filter period, VIV diameter
- [[Modellinglinefeeding.md|Modelling line feeding]] -- line feeding and inactive lines
- [[Linedata,Feeding.md|Line data: Feeding]] -- initial arc length
- [[3Dviews.md|3D views]] -- active line visibility
- [[Coordinatesystems.md|Coordinate systems]] -- global axes
