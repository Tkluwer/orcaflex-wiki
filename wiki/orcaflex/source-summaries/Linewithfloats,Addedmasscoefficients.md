---
title: "Line with floats: Added mass coefficients"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linewithfloats,Addedmasscoefficients.htm"
toc_path: "Modelling, data and results|Lines|Line with floats"
source_hash: "pages/cc165e15fe6e68b5983e25f2e139a1a49ebea9fe.html"
topics: [line with floats, added mass coefficients, normal added mass, axial added mass, line type wizard, homogeneous pipe category, general category]
entities_referenced: [LineWithFloats, LineType]
concepts_referenced: [added mass coefficients, normal added mass coefficient, axial added mass coefficient, homogeneous pipe category, general category, base line type, float properties, reference volume, seawater density]
related_pages: ["Linewithfloats.md", "Linewithfloats,Normaldragcoefficient.md", "Linewithfloats,Propertiesofbaselinetype.md", "Linewithfloats,Propertiesofthefloats.md", "Linetypewizard.md", "Linetypes,Data.md"]
last_ingested: "2026-05-05"
---
# Line with floats: Added mass coefficients

## Summary
This page presents the formulae derived by the line type wizard for normal and axial added mass coefficients of a line with floats. The derivation follows a similar approach to that for normal drag coefficients, with the reference volume being the volume of the derived line type and using the density of seawater. The precise formulae depend on whether the base line type is of the homogeneous pipe category or the general category.

## Key Content

### Normal added mass coefficient

Applying a similar analysis to that for drag coefficients to the added mass per unit length in the $x$-direction of the derived line:

\begin{equation}
    A\!M_\mathrm{x} = \rho\, \frac{\pi}{4} O\!D^2 \C{ax}
\end{equation}

in which the reference volume is the volume of the derived line type and $\rho$ the density of seawater, we arrive at the corresponding formulae for added mass coefficients for the derived line type.

For a base line type of the [[Linetypes,Data.md|homogeneous pipe category]]:

\begin{equation}
    \begin{aligned}
        \C{ax} &=
            C_{\mathrm{an}f} \frac{d_f^2}{O\!D^2} \frac{l_f}{s_f}
            + C_{\mathrm{an}l} \frac{O\!D_l^2}{O\!D^2} \frac{s_f-l_f}{s_f} \\
        \C{ay} &=\ \sim
    \end{aligned}
\end{equation}

For a [[Linetypes,Data.md|general category]] base line type:

\begin{equation}
    \begin{aligned}
        \C{ax} &=
            C_{\mathrm{an}f} \frac{d_f^2}{O\!D^2} \frac{l_f}{s_f}
            + C_{\mathrm{ax}l} \frac{O\!D_l^2}{O\!D^2} \frac{s_f-l_f}{s_f} \\
        \C{ay} &=\begin{cases}
            \, \sim & \text{if $C_{\mathrm{ay}l}=\, \sim$} \\
            C_{\mathrm{an}f} \cfrac{d_f^2}{O\!D^2} \cfrac{l_f}{s_f}
            + C_{\mathrm{ay}l} \cfrac{O\!D_l^2}{O\!D^2} \cfrac{s_f-l_f}{s_f} & \text{otherwise}
        \end{cases}
    \end{aligned}
\end{equation}

### Axial added mass coefficient

The added mass coefficients follow in a similar way to $\C{ax}$ above. The reference volumes for the derived line type and for the floats and exposed part of the underlying base line are the same in axial flow as in normal flow, so we can simply take either of the above expressions for the added mass coefficient $\C{ax}$ in normal flow and replace the coefficients for normal flow with those for axial flow:

\begin{equation}
    \C{aa} =
        C_{\mathrm{aa}f} \frac{d_f^2}{O\!D^2} \frac{l_f}{s_f}
        + C_{\mathrm{aa}l} \frac{O\!D_l^2}{O\!D^2} \frac{s_f-l_f}{s_f}
\end{equation}

## Cross-References
- Line type wizard: references [[Linetypewizard.md|line type wizard]]
- Normal and axial added mass coefficients: references `Linetypes,Addedmass,inertia,slamdata.htm#LineTypeAddedMass`
- Line with floats overview: references [[Linewithfloats.md|line with floats]]
- Normal drag coefficient (similar derivation): references [[Linewithfloats,Normaldragcoefficient.md|normal drag coefficients]]
- Base line type properties: references [[Linewithfloats,Propertiesofbaselinetype.md]]
- Float properties: references [[Linewithfloats,Propertiesofthefloats.md]]
- Line type categories: references [[Linetypes,Data.md#LineTypeCategory]]
