---
title: "Modelling stress joints"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Modellingstressjoints.htm"
toc_path: "Modelling, data and results|Lines"
source_hash: "a1836c7a71e9b36c9d4bf53eb75dd4b795a54a83.html"
topics: [modelling, stress-joints, tapered-profile, homogeneous-pipe, segmentation, profiled-line-types]
entities_referenced: ["Line", "Line Type"]
concepts_referenced: ["stress-joint", "profiled-line-type", "tapered-cross-section", "arc-length-convention", "profile-graph"]
related_pages: ["Modellingbendrestrictors.md", "Linetypes,Data.md", "Linetypes,Geometry,massexpansiondata.md", "Linedata,Structure.md", "Variabledata.md"]
last_ingested: "2026-05-05"
---
# Modelling stress joints

## Summary
This page describes how to model tapered stress joints in OrcaFlex using profiled line types. It covers the step-by-step setup procedure, segmentation considerations for accurate taper modelling, and the critical arc length convention (profile increases from end A towards end B) that can trip up users placing stress joints at end B. Worked examples with figures show both incorrect and corrected configurations.

## Key Content

### Overview
A tapered stress joint is a riser joint with a tapered cross section. Stress joints are used to spread loads over a critical section of the riser. Stress joints are typically fabricated from steel or titanium.

### Setup Procedure
Stress joints are modelled using profiled line types:

1. Create a line type with the homogeneous pipe category and set inner diameter, material data (Young's modulus, Poisson ratio, material density), hydrodynamic properties, etc.
2. Create a **line type diameter** variable data source which defines the stress joint profile.
3. Set the line type outer diameter to refer to the variable data source of the profile.
4. Set the line type data item on the structure page of the line data form to refer to the profiled line type.

### Segmentation Considerations
OrcaFlex line segments are straight -- the diameter is constant over the segment length. Each segment in a profile line section has a diameter defined by evaluating the profile data at the mid-point of the segment. Typically, you will need quite short segments to model the taper accurately.

However, since a stress joint is usually placed in a region of concentrated stress which would already require short segments for accurate modelling, the use of straight segments is not in practice a significant limitation. **In order to determine an appropriate segment length, we recommend that you perform sensitivity studies on segment length.**

### Arc Length Convention
Profile arc length is defined relative to the start of the line section and increases from end A towards end B.

This convention has important practical implications. A stress joint profile with the thicker end at arc length 0 would commonly be used in the first section of a line (near end A). If the stress joint is located adjacent to end B of the line, the end A to end B convention means the stress joint would be **incorrectly configured** -- the taper would point the wrong way.

To fix this, simply **reverse the profile data** using the reverse button on the variable data form. The line profile graph (available from the line data form) makes it easy to verify that data are applied as intended.

## Cross-References
- [[Modellingbendrestrictors.md]] -- The profile direction discussion is equally applicable to bend stiffeners
- [[Linetypes,Data.md]] -- Line type data and category
- [[Linetypes,Geometry,massexpansiondata.md]] -- Profiled line types
- [[Linedata,Structure.md]] -- Line structure and profile graph
- [[Variabledata.md]] -- Variable data (not yet ingested)
