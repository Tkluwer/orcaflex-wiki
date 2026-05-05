---
title: "Modelling spool pieces"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Modellingspoolpieces.htm"
toc_path: "Modelling, data and results|Lines"
source_hash: "84c9e306b554e7afd45570edf47edbe50cff4014.html"
topics: [modelling, spool-pieces, pre-bend, curvature, rigid-jumpers, lines]
entities_referenced: ["Line"]
concepts_referenced: ["pre-bend", "curvature", "spool-pieces", "bend-axis", "line-sections"]
related_pages: ["Linedata,Pre-bend.md", "Linedata,Structure.md"]
last_ingested: "2026-05-05"
---
# Modelling spool pieces

## Summary
This page describes how to model spool pieces, rigid jumpers, and similar items with curved unstressed shapes using OrcaFlex's pre-bend line facility. It explains how to divide a bent shape into line sections, how to specify curvature either by components or by bend angle/radius/direction, and provides worked examples with figures for both simple and complex bends.

## Key Content

### Overview
Spool pieces, rigid jumpers, and similar items with the characteristic of being curved in their unstressed state can be represented by a pre-bent line. The pre-bend data describe the path that the line takes through space in 3D.

### Setting Pre-Bend Data
The bent shape must be separated into sections that correspond to line sections in OrcaFlex. Each OrcaFlex line section can represent either a straight length or a constant curvature bend in a single plane of bending. The more complex the bend, the greater the number of sections required.

The node at the start of each section provides the reference axes for the pre-bend of that line section. Views of the unstressed line shape and node axes are provided by the **view pre-bend shape** button.

### Simple Example: Bend About Local x-Axis
A line that begins with a straight length, then has a bend of constant curvature about the local $x$ axis. At least two line sections are needed: one for the straight length and another for the bend. More sections can be used, for example to vary segmentation.

For each bent section, you must provide curvature and bending axis, by defining either the **curvature components** or the **bend angle, radius, and direction**.

For this example, the bend axis coincides with the $x$ axis so its direction $\theta$ is $0\degree$. The bend angle $\alpha$ is $90\degree$. Enter either section length $l$ or bend radius $r$; the other quantity is automatically updated.

To specify by curvature directly:

$$(c_x, c_y) = \left( \frac{\alpha}{l}, 0 \right)$$

where:
- $l$, the section length, is the length of straight line consumed by forming the required bend.
- $\alpha$ is the bend angle measured in radians.

### Complex Example: Bend About Both Local Axes
A shape with a single constant curvature but with the bend axis between the reference $x$ and $y$ axes.

If specified by bend angle, the definition is the same as the simple case but with bend axis direction $\theta$ (e.g., approximately $30\degree$).

If specified by curvature components:

$$(c_x, c_y) = \left( \frac{\alpha\cos\theta}{l}, \frac{\alpha\sin\theta}{l} \right)$$

## Cross-References
- [[Linedata,Pre-bend.md]] -- Pre-bend data (not yet ingested)
- [[Linedata,Structure.md]] -- Line structure and section data
