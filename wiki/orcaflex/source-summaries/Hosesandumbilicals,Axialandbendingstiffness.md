---
title: "Hoses and umbilicals: Axial and bending stiffness"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Hosesandumbilicals,Axialandbendingstiffness.htm"
toc_path: "Modelling, data and results|Lines|Hoses and umbilicals"
source_hash: "pages/9adf821c00909a1653120527efb69224d30b1a74.html"
topics: [hoses, umbilicals, axial stiffness, bending stiffness, compression is limited, line type wizard, hose types, high pressure hose, low pressure hose, fold-flat hose]
entities_referenced: [Hose, Umbilical, LineType]
concepts_referenced: [axial stiffness, bending stiffness, compression is limited, inner diameter, outer diameter, stiffness data]
related_pages: ["Hosesandumbilicals.md", "Linetypewizard.md"]
last_ingested: "2026-05-05"
---
# Hoses and umbilicals: Axial and bending stiffness

## Summary
This page documents how the line type wizard derives axial and bending stiffness data for hoses and umbilicals, and sets the compression-is-limited flag. Axial and bending stiffness for hoses are functions of inner diameter, with separate formulae for high pressure, low pressure, and fold-flat types. For umbilicals, both stiffnesses are functions of outer diameter. Compression is not limited for either hoses or umbilicals because bending stiffness is significant.

## Key Content

### Hoses

For each type of hose the axial and bending stiffnesses are calculated as a function of *inner* diameter:

\begin{aligned}
    \text{axial stiffness} &= \begin{cases}
        2.80{\times}10^6\, I\!D\ \text{ kN} &\text{for high pressure } (40\%-160\%) \\
        3.40{\times}10^4\, I\!D\ \text{ kN} &\text{for low pressure } \\
        6.56{\times}10^3\, I\!D\ \text{ kN} &\text{for fold-flat }
    \end{cases} \\
    \\
    \text{bending stiffness} &= \begin{cases}
        3{\times}10^4\, I\!D^4\ \text{ kN m$^2$} &\text{for high pressure } (45\%-300\%) \\
        6{\times}10^2\, I\!D^3\ \text{ kN m$^2$} &\text{for low pressure } \\
        1{\times}10^3\, I\!D^3\ \text{ kN m$^2$} &\text{for fold-flat }
    \end{cases}
\end{aligned}

The ranges in parentheses (e.g., 40%-160%) indicate the minimum and maximum of the ratio of the observed value to the fitted value for the data set.

### Umbilicals

For umbilicals, the axial stiffness has been estimated as a function of *outer* diameter:

\begin{aligned}
    \text{axial stiffness} &= 1.44{\times}10^6 O\!D \text{ kN} (15\%-415\%)\\
    \text{bending stiffness} &= 3{\times}10^3 O\!D^3 \text{ kN} (55\%-240\%)
\end{aligned}

### Compression is limited

As the bending stiffness is significant for both hoses and umbilicals, compression is *not* limited.

## Cross-References
- Line type wizard: references [[Linetypewizard.md|line type wizard]]
- Stiffness data: references `Linetypes,Structuredata.htm#LineTypeAxialStiffness`
- Compression is limited: references `Linetypes,Limitsdata.htm#LineTypeLimitCompression`
- Hoses and umbilicals overview: references [[Hosesandumbilicals.md|hoses and umbilicals]]
