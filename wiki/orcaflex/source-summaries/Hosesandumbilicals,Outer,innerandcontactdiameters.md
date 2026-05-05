---
title: "Hoses and umbilicals: Outer, inner and contact diameters"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Hosesandumbilicals,Outer,innerandcontactdiameters.htm"
toc_path: "Modelling, data and results|Lines|Hoses and umbilicals"
source_hash: "pages/cb63493af4d10379be137bfe515becaaa16a957c.html"
topics: [hoses, umbilicals, outer diameter, inner diameter, contact diameters, line type wizard, high pressure hose, low pressure hose, fold-flat hose]
entities_referenced: [Hose, Umbilical, LineType]
concepts_referenced: [outer diameter, inner diameter, contact diameters, tilde value]
related_pages: ["Hosesandumbilicals.md", "Hosesandumbilicals,Dataforhoses.md", "Hosesandumbilicals,Dataforumbilicals.md", "Linetypewizard.md"]
last_ingested: "2026-05-05"
---
# Hoses and umbilicals: Outer, inner and contact diameters

## Summary
This page describes how the line type wizard sets up outer diameter, inner diameter, and contact diameters for hoses and umbilicals. For hoses, the inner diameter and type are wizard input data; the outer diameter is a function of inner diameter and hose type. For umbilicals, the outer diameter is input data and the inner diameter is set to zero. Contact diameters are set to '~' (OrcaFlex's "not applicable" value) for both.

## Key Content

### Hoses

The hose inner diameter $I\!D$ and type are [[Hosesandumbilicals,Dataforhoses.md|input data]]; the outer diameter $O\!D$ is a function of the inner diameter and hose type:

\begin{equation}
    O\!D = \begin{cases}
        1.40\, I\!D\ \text{ m} &\text{for high pressure } (90\%-150\%) \\
        1.28\, I\!D\ \text{ m} &\text{for low pressure } \\
        1.34\, I\!D\ \text{ m} &\text{for fold-flat }
    \end{cases}
\end{equation}

The contact diameters are set to '~'.

### Umbilicals

The outer diameter $O\!D$ is [[Hosesandumbilicals,Dataforumbilicals.md|input data]]; the inner diameter $I\!D$ is set to zero.

The contact diameters are set to '~'.

## Cross-References
- Line type wizard: references [[Linetypewizard.md|line type wizard]]
- Outer and inner diameters (geometry, mass & expansion): references `Linetypes,Geometry,massexpansiondata.htm#LineTypeDiameters`
- Contact diameters: references `Linetypes,Contactdata.htm`
- Hoses and umbilicals overview: references [[Hosesandumbilicals.md|hoses and umbilicals]]
- Hose input data: references [[Hosesandumbilicals,Dataforhoses.md|data for hoses]]
- Umbilical input data: references [[Hosesandumbilicals,Dataforumbilicals.md|data for umbilicals]]
