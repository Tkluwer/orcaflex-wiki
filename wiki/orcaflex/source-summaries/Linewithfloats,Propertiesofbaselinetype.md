---
title: "Line with floats: Properties of base line type"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linewithfloats,Propertiesofbaselinetype.htm"
toc_path: "Modelling, data and results|Lines|Line with floats"
source_hash: "pages/ef34ff6a7f9a4c014cd13a212848daa97fd2e7e8.html"
topics: [line with floats, base line type, notation, outer diameter, inner diameter, mass per unit length, drag diameters, drag coefficients, added mass coefficients, homogeneous pipe, general line type]
entities_referenced: [LineWithFloats, LineType]
concepts_referenced: [base line type, circular cross section, homogeneous pipe category, general category, normal drag diameter, axial drag diameter, normal drag coefficient, axial drag coefficient, normal added mass coefficient, axial added mass coefficient]
related_pages: ["Linewithfloats.md", "Linewithfloats,Propertiesofthefloats.md", "Linetypes,Data.md"]
last_ingested: "2026-05-05"
---
# Line with floats: Properties of base line type

## Summary
This page defines the notation used for the base line type when modelling lines with floats in OrcaFlex. The base line type is the underlying line onto which floats are to be attached, assumed to be of circular cross section. It may be of either the homogeneous pipe or general line type category. All the key geometric, mass, drag, and added mass properties are listed with their symbols, which are used across all the line-with-floats derivation pages.

## Key Content

When modelling lines with floats, the line without floats is referred to as the *base line type*. It is assumed to be of circular cross section, and may be of either the homogeneous pipe or general [[Linetypes,Data.md|line type category]]. We use the following notation for its properties.

\begin{align*}
O\!D_l &= \text{outer diameter} \\
I\!D_l &= \text{inner diameter} \\
m_l &= \text{mass per unit length} \\
d_{\mathrm{n}l} &= \text{normal drag diameter} \\
d_{\mathrm{a}l} &= \text{axial drag diameter} \\
C_{\mathrm{Dn}l} &= \text{normal drag coefficient (for a homogeneous pipe)} \\
C_{\mathrm{Dx}l},C_{\mathrm{Dy}l} &= \text{$x$ and $y$ drag coefficients (for a general line type)} \\
C_{\mathrm{Da}l} &= \text{axial drag coefficient} \\
C_{\mathrm{an}l} &= \text{normal added mass coefficient (for a homogeneous pipe)} \\
C_{\mathrm{ax}l},C_{\mathrm{ay}l} &= \text{$x$ and $y$ added mass coefficients (for a general line type)} \\
C_{\mathrm{aa}l} &= \text{axial added mass coefficient} \\
\end{align*}

The *normal* added mass coefficients, $C_{\mathrm{an}l}$, $C_{\mathrm{ax}l}$, $C_{\mathrm{ay}l}$ are commonly taken as 1.0 for circular section; the *axial* added mass coefficient $C_{\mathrm{aa}l}$ is commonly taken to be zero.

## Cross-References
- Line with floats overview: references [[Linewithfloats.md|modelling lines with floats]]
- Float properties (notation): references [[Linewithfloats,Propertiesofthefloats.md]]
- Line type categories: references [[Linetypes,Data.md#LineTypeCategory]]
