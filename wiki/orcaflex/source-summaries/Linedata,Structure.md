---
title: "Line data: Structure"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linedata,Structure.htm"
toc_path: "Modelling, data and results|Lines|Line data"
source_hash: "3aa57dca2e3acaf42f1c8213897367075a6a0242.html"
topics: ["line", "structure", "segmentation", "section", "expansion", "clash-check", "profile", "linedata"]
entities_referenced: ["Line", "LineType"]
concepts_referenced: ["line-section", "section-weighting", "unstretched-length", "expansion-factor", "target-segment-length", "segmentation", "clash-checking", "profiled-line-types", "thermal-expansion", "strain", "effective-tension", "cumulative-length"]
related_pages: ["Linedata.md", "Linetypes,Data.md", "Linedata,Endconnections.md", "Linedata,Contents.md", "Linetypes,Structuredata.md", "Linetypes,Geometry,massexpansiondata.md", "Variabledata.md"]
last_ingested: "2026-05-05"
---
# Line data: Structure

## Summary
This page documents the structure data for an OrcaFlex line, covering how each line is composed of multiple sections with different properties defined sequentially from end A to end B. It specifies line type assignment, section weighting (for lines where length is calculated from end positions), unstretched section length, expansion factors (including variable time-dependent sources), segmentation control (target segment length or number of segments), clash check enabling, and reporting columns for cumulative length and segments. A profile graph button allows visual inspection of inner and outer radii variation with arc length.

## Key Content

### Line Type
The [line type](Linetypes,Data.htm) holds the data for the physical properties of the section.

### Section Weighting
Only available when the [length and end orientations are calculated from end positions](Linedata.htm#LineLengthAndEndOrientations). In this case, the total length of the line is enforced to be equal to the distance between end A and end B, as defined by the line's [end position data](Linedata,Endconnections.htm#LineDataEndPosition). If the line is composed of multiple sections, then this total length is split between the individual sections according to the defined *section weightings*. For example, a section with a weighting of 2 would be twice as long as a section with a weighting as 1, but the combined length of all the sections would always add up to the direct span between the two line ends.

### Section Length
The unstretched length of the section. This is the unstressed length (i.e. zero wall tension) at atmospheric pressure inside and out. Length changes due to external and [internal pressure](Linedata,Contents.htm#LineContentsPressure), and allowing for the [Poisson ratio](Linetypes,Structuredata.htm#PoissonRatio) effect, are calculated and allowed for by OrcaFlex.

If the line type is [profiled](Linetypes,Geometry,massexpansiondata.htm#ProfiledLineTypes) then the section length is determined by the profile data and so cannot be edited here.

If the [length and end orientations are calculated from end positions](Linedata.htm#LineLengthAndEndOrientations) and the line type is [profiled](Linetypes,Geometry,massexpansiondata.htm#ProfiledLineTypes) then the section length will be determined by the end positions rather than the profile length. If the calculated length and the profile length do not match, then the profile will be interpreted as follows:

1. If the calculated length is shorter than the profile length, then the profile data will be truncated at the calculated length.
2. If the calculated length is longer than the profile length, then the profile data will be extended using the diameter of the last entry in the profile table.

### Expansion Factor
This factor is applied to the unstretched section length to represent, for example, thermal expansion or contraction. A constant value of ~ here has the same meaning as a value of 1: the unstretched length is unchanged.

As an alternative to a constant value, you can instead set up a [variable data source](Variabledata.htm), which defines a table of expansion factor against simulation time to represent time-varying changes in unstretched length. This varying multiplicative factor is applied to the unstretched length when calculating total mean axial strain, which in turn is used to [calculate effective tension](Linetheory,Calculationstage1tensionforces.htm#LinesCalculatingTensionForces).

**Notes:**

| | |
|---|---|
| Expansion factor is only used in the calculation of strain. It has no effect on mass, buoyancy, drag, added mass etc. |
| The expansion factor mechanism is not intended to model line payout or haul in. This should instead be modelled using the [line feeding](Modellinglinefeeding.htm) feature. |
| An expansion factor cannot be used in conjunction with an [expansion table](Linetypes,Geometry,massexpansiondata.htm#ExpansionTable) defined on the underlying line type. OrcaFlex only permits one or the other to be in use for a given line section. |

### Target Segment Length, Number of Segments
These determine the segmentation of the section.

If the target segment length is set to '~', then the number of segments in the section is set according to the **number of segments**.

Otherwise, the segmentation is based on the target segment length and the **number of segments** data item is not editable: it reports the actual number of segments used, which is calculated as (section length / target segment length) rounded to the nearest integer.

**Note:** It is usually preferable to determine segmentation by defining the value of target segment length. This allows you to alter *section* lengths without altering their *segment* length.

### Clash Check
Clash modelling for this section is included when this data item is checked. Otherwise the section will be ignored for clashing purposes.

**Notes:**

| | |
|---|---|
| Line clashing is not modelled during statics. |
| Clash checking is quite time consuming, so you should only include clash checking for those sections for which you need [clashing](Linetheory,Clashing.htm) to be enabled. |

### Cumulative Length, Cumulative Segments
These columns report the cumulative length and cumulative number of segments, counting from the first section. The values are for reporting purposes only and cannot be edited.

### Profile Graph
The profile graph button shows a graph of the inner and outer radii of the line as they vary with arc length. This is especially useful to check that [stress joint](Modellingstressjoints.htm) and [bend stiffener](Modellingbendrestrictors.htm#ModellingBendStiffeners) data have been correctly entered.

## Cross-References
- [[Linetypes,Data.md|Line type data]] -- holds the physical properties of each section
- [[Linedata.md|Line data]] -- parent page for line data
- [[Linedata,Endconnections.md|Line data: End connections]] -- end position data referenced for calculated lengths
- [[Linedata,Contents.md|Line data: Contents]] -- internal pressure data
- [[Linetypes,Structuredata.md|Line type: Structure data]] -- Poisson ratio and axial stiffness
- [[Linetypes,Geometry,massexpansiondata.md|Line type: Geometry and mass expansion data]] -- profiled line types and expansion tables
- [[Variabledata.md|Variable data]] -- used for time-varying expansion factors
- [[Linetheory,Calculationstage1tensionforces.md|Line theory: Calculation stage 1 tension forces]] -- how expansion factor feeds into tension
- [[Modellinglinefeeding.md|Modelling line feeding]] -- proper mechanism for payout/haul-in
- [[Linetheory,Clashing.md|Line theory: Clashing]] -- clash modelling details
- [[Modellingstressjoints.md|Modelling stress joints]] -- checked via profile graph
- [[Modellingbendrestrictors.md|Modelling bend restrictors]] -- bend stiffener data checked via profile graph
