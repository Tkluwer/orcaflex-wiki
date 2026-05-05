---
title: "Line with floats: Outer, inner and contact diameters"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linewithfloats,Outer,innerandcontactdiameters.htm"
toc_path: "Modelling, data and results|Lines|Line with floats"
source_hash: "pages/4def3caedc3a4d050720cb2d72ece7ba072fa1e9.html"
topics: [line with floats, outer diameter, inner diameter, contact diameters, line type wizard, float clearance]
entities_referenced: [LineWithFloats, LineType]
concepts_referenced: [outer diameter, inner diameter, outer contact diameter, inner contact diameter, derived line type, volume per unit length, float clearance]
related_pages: ["Linewithfloats.md", "Linewithfloats,Propertiesofbaselinetype.md", "Linewithfloats,Propertiesofthefloats.md", "Linetypewizard.md"]
last_ingested: "2026-05-05"
---
# Line with floats: Outer, inner and contact diameters

## Summary
This page describes how the line type wizard sets up the outer diameter, inner diameter, and contact diameters for a line with floats. The outer diameter of the derived line type is calculated from its volume per unit length, equating the volume of the derived line to that of the base line type plus floats. The inner diameter is unaffected. The outer contact diameter is set to the float diameter to allow float clearance reporting, while the inner contact diameter remains that of the base line type.

## Key Content

### Outer diameter

The outer diameter $O\!D$ of the derived line type is calculated from its volume per unit length. The volume per unit length of the line with floats, $v_{lf}$, is:

\begin{equation}
    v_{lf} = \frac{\pi}{4}\, O\!D_l^2 + \frac{v_f}{s_f}
\end{equation}

and we know that the volume per unit length of the derived line type is:

\begin{equation}
    v = \frac{\pi}{4}\, O\!D^2
\end{equation}

Equating $v$ and $v_{lf}$ then, we arrive at an expression for the derived line type outer diameter:

\begin{equation}
    O\!D = \left(O\!D_l^2 + \frac{4}{\pi}\frac{v_f}{s_f}\right)^{1/2}
\end{equation}

### Inner diameter

The inner diameter is unaffected by the addition of floats, so is set to be the same as that of the base line type.

### Outer contact diameter

The outer contact diameter is given the same value as the float diameter $d_f$. This allows float clearance to be reported through the line contact clearance result.

### Inner contact diameter

The inner contact diameter is given the same value as the base line type.

## Cross-References
- Line type wizard: references [[Linetypewizard.md|line type wizard]]
- Outer and inner diameters (geometry, mass & expansion): references `Linetypes,Geometry,massexpansiondata.htm#LineTypeDiameters`
- Outer contact diameter: references `Linetypes,Contactdata.htm#LineTypeOuterContactDiameter`
- Inner contact diameter: references `Linetypes,Contactdata.htm#LineTypeInnerContactDiameter`
- Line with floats overview: references [[Linewithfloats.md|line with floats]]
- Base line type properties: references [[Linewithfloats,Propertiesofbaselinetype.md]]
- Float properties: references [[Linewithfloats,Propertiesofthefloats.md]]
- Line contact clearance: references `Lineresults,Contact.htm#LineResultsClearance`
