---
title: "Line with floats: Properties of the floats"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linewithfloats,Propertiesofthefloats.htm"
toc_path: "Modelling, data and results|Lines|Line with floats"
source_hash: "pages/7079473fe9c5f8c95022a99998d8c75221b2b3c5.html"
topics: [line with floats, float properties, float length, float diameter, float density, float pitch, float hardware mass, drag coefficients, added mass coefficients, float volume, float mass]
entities_referenced: [LineWithFloats, LineType]
concepts_referenced: [float properties, float geometry, float pitch, float density, float hardware mass, normal drag coefficient, axial form drag coefficient, axial skin drag coefficient, normal added mass coefficient, axial added mass coefficient, float volume, float mass]
related_pages: ["Linewithfloats.md", "Linewithfloats,Propertiesofbaselinetype.md", "Linewithfloats,Data.md"]
last_ingested: "2026-05-05"
---
# Line with floats: Properties of the floats

## Summary
This page defines the notation for the float properties when modelling lines with floats. The floats are assumed to be short cylinders fitted co-axially on the line at constant spacing. All key geometric, material, and hydrodynamic properties are listed with their symbols. The page also derives the formulae for the volume and mass of each individual float from these parameters.

## Key Content

When modelling lines with floats, the floats are assumed to be short cylinders fitted co-axially on the line at constant spacing. The following notation is used for the float properties.

\begin{align*}
l_f &= \text{length} \\
d_f &= \text{diameter} \\
\rho_f &= \text{density} \\
s_f &= \href{LinewithFloats.htm}{\text{float pitch}} \\
m_h &= \text{float hardware mass (e.g. fixing clamps, bolts, etc.)} \\
C_{\mathrm{Dn}f} &= \text{normal drag coefficient} \\
C_{\mathrm{Da}f1} &= \text{axial drag coefficient due to form} \\
C_{\mathrm{Da}f2} &= \text{axial drag coefficient due to skin friction} \\
C_{\mathrm{an}f} &= \text{normal added mass coefficient} \\
C_{\mathrm{aa}f} &= \text{axial added mass coefficient} \\
\end{align*}

With this notation, and that for the [[Linewithfloats,Propertiesofbaselinetype.md|base line type]], the volume occupied by an individual float is:

\begin{equation}
    v_f = \frac{\pi}{4} \left(d_f^2 - O\!D_l^2\right) l_f
\end{equation}

and the mass of each float follows as:

\begin{equation}
    m_f = v_f \rho_f + m_h
\end{equation}

## Cross-References
- Line with floats overview (float pitch definition): references [[Linewithfloats.md|float pitch]]
- Base line type properties (notation): references [[Linewithfloats,Propertiesofbaselinetype.md|base line type]]
- Line with floats wizard data: references [[Linewithfloats,Data.md]]
