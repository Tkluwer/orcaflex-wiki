---
title: "Line with floats: Mass per unit length"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linewithfloats,Massperunitlength.htm"
toc_path: "Modelling, data and results|Lines|Line with floats"
source_hash: "pages/d1636945ad842820c3593f6f5cf77d8d827f5a43.html"
topics: [line with floats, mass per unit length, smeared properties, line type wizard, base line type, float mass]
entities_referenced: [LineWithFloats, LineType]
concepts_referenced: [mass per unit length, base line type, float distribution, smeared mass]
related_pages: ["Linewithfloats.md", "Linewithfloats,Propertiesofbaselinetype.md", "Linewithfloats,Propertiesofthefloats.md", "Linetypewizard.md"]
last_ingested: "2026-05-05"
---
# Line with floats: Mass per unit length

## Summary
This page presents the formula used by the line type wizard to derive the mass per unit length for a line with floats. The derived mass is simply the base line type's mass per unit length plus each float's mass smeared over the float pitch — i.e., the float mass per unit length added to the base line's mass.

## Key Content

The line type wizard derives the mass per unit length $m$ for a line with floats from the corresponding value for the base line type and from the float distribution along the line:

\begin{equation}
    m = m_l + \frac{m_f}{s_f}
\end{equation}

where:
- $m_l$ is the mass per unit length of the base line type
- $m_f$ is the mass of each individual float
- $s_f$ is the float pitch (spacing between float centres)

## Cross-References
- Line type wizard: references [[Linetypewizard.md|line type wizard]]
- Mass per unit length (geometry, mass & expansion): references `Linetypes,Geometry,massexpansiondata.htm#LineTypeUnitMass`
- Line with floats overview: references [[Linewithfloats.md|line with floats]]
- Base line type properties: references [[Linewithfloats,Propertiesofbaselinetype.md]]
- Float properties: references [[Linewithfloats,Propertiesofthefloats.md]]
