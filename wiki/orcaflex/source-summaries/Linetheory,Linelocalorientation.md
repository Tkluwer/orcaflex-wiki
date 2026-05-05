---
title: "Line theory: Line local orientation"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linetheory,Linelocalorientation.htm"
toc_path: "Theory|Line theory"
source_hash: "fade7779fb3330e37718142ccbf2ce3e7ec7f73a.html"
topics: ["line theory", "local orientation", "local axes", "torsion", "no-twist", "end axes"]
entities_referenced: ["Line"]
concepts_referenced: ["local axes", "local orientation", "torsion", "no-twist assumption", "end axes", "azimuth", "declination"]
related_pages: ["Linetheory,Overview.md", "Linetheory,Lineendorientation.md", "Linedata,Endconnections.md", "Linedata.md"]
last_ingested: "2026-05-05"
---
# Line theory: Line local orientation

## Summary
This page describes how local axes $Pxyz$ are defined at any point along a line in OrcaFlex. At the line ends the local axes are the end axes $Exyz$ specified by the end orientation angles. For interior points, the calculation depends on whether torsion is included in the model: with torsion, the torsional properties determine the orientation; without torsion, a no-twist assumption is applied stepping from end A node by node. A note warns about interpreting orientation results when end A is free or released.

## Key Content

At any point $P$, the line orientation is defined by its local axes $P\urm{xyz}$. $P\urm{z}$ is in the axial direction, towards end B, and is determined by the azimuth and declination angles; $P\urm{x}$ and $P\urm{y}$ are normal to the line axis.

At the ends of the line, these local axes are referred to as the [[Linetheory,Lineendorientation.md|end axes]] $Exyz$, and their directions are specified by the [[Linedata,Endconnections.md#LineDataEndOrientation|end orientation angles]] on the line data form.

At points on the line other than the ends, the calculation of the local orientation depends on whether [[Linedata.md#IncludeTorsion|torsion is included]]:

1. If torsion *is* included then the local $P\urm{xyz}$ directions are calculated using the specified torsional properties of the line.
2. If torsion *is not* included then the local directions at $P$ are calculated by assuming that no twisting occurs anywhere along the line between end A and $P$. OrcaFlex starts with the orientation at end A (as specified by its [[Linedata,Endconnections.md#LineDataEndOrientation|end orientation angles]]), and steps along the line from node to node, using the no-twist assumption at each step to calculate the next node's local orientation, up to point $P$.

> **Note:** If end A is free or if it is [[Linedata,Endconnections.md#LineRelease|released]] then the local orientations are calculated as if end A was connected to an object aligned with the global axes. You should therefore exercise caution when interpreting results which depend on the local orientations of the line in these cases.

## Cross-References

**Pages existing in the wiki:**
- [[Linetheory,Overview.md|Line theory overview]] -- parent theory section
- [[Linetheory,Lineendorientation.md|Line end orientation]] -- how end axes $Exyz$ are defined
- [[Linedata,Endconnections.md|Line data: End connections]] -- end orientation angles and release settings
- [[Linedata.md|Line data]] -- torsion inclusion toggle

**Pages not yet ingested (original URLs noted):**
- `Coordinatesystems.htm` -- coordinate systems and frames of reference
- `Lineresults,Angles.htm` -- line results for azimuth and declination angles
