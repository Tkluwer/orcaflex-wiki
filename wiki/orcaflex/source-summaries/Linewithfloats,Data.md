---
title: "Line with floats: Data"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linewithfloats,Data.htm"
toc_path: "Modelling, data and results|Lines|Line with floats"
source_hash: "pages/66ab11a2dff43f829a0e06c2b18d23ed785b4b19.html"
topics: [line with floats, wizard data, base line type, float diameter, float length, float pitch, float material density, float hardware mass, drag coefficients, added mass coefficients]
entities_referenced: [LineWithFloats, LineType]
concepts_referenced: [base line type, float diameter, float pitch, float length, float material density, float hardware mass, normal drag coefficient, axial form drag coefficient, axial skin drag coefficient, added mass coefficients]
related_pages: ["Linewithfloats.md", "Linetypewizard.md", "Linetypes,Data.md"]
last_ingested: "2026-05-05"
---
# Line with floats: Data

## Summary
This page lists the input data required by the line type wizard to generate a single line type combining the properties of a base line type and attached floats. Ten data items are required: the base line type itself, float geometry (diameter, length, pitch), float material density, hardware mass, two normal drag parameters (coefficient and two axial coefficients for form and skin drag), and two added mass coefficients (normal and axial). The float diameter must exceed the base line type's outer diameter.

## Key Content

### Overview

To generate data for a single line type combining the properties of the base line type and the floats, the line type wizard requires you to specify the existing underlying base line type, onto which the floats will be added, and various properties of the floats. The data required by the wizard are:

### Base Line Type

The line type on which the floats are mounted.

### Float Diameter

The outside diameter of each float. It must be larger than the outside diameter of the base line type.

### Float Length

The axial length of each float.

### Float Pitch

The average distance between the centres of adjacent floats.

### Float Material Density

The density of the material forming the floats, excluding additional items such as fixing material.

### Float Hardware Mass

The extra mass due to the addition of the floats, over and above that due to their material density. This accounts for items such as the clamping/fixing mechanisms.

### Float Normal Drag Coefficient

The drag coefficient associated with the float for flow normal to the line.

### Float Axial Form Drag Coefficient

The drag coefficient associated with the float, due to the projected annulus area of the end of the float, for flow along the axis of the line.

### Float Axial Skin Drag Coefficient

The drag coefficient associated with the float, due to the floats' skin friction, for flow along the axis of the line.

### Float Normal Added Mass Coefficient

The added mass coefficient for flow normal to the line.

### Float Axial Added Mass Coefficient

The added mass coefficient for flow along the axis of the line.

## Cross-References
- Line with floats (overview and derivation): references [[Linewithfloats.md|combining the properties of the base line type and the floats]]
- Line type wizard: references [[Linetypewizard.md|line type wizard]]
