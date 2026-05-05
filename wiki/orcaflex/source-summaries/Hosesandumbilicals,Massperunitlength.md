---
title: "Hoses and umbilicals: Mass per unit length"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Hosesandumbilicals,Massperunitlength.htm"
toc_path: "Modelling, data and results|Lines|Hoses and umbilicals"
source_hash: "pages/906f977f65059206f8cd59a2d88ea2f0d1404dda.html"
topics: [hoses, umbilicals, mass per unit length, line type wizard, inner diameter, outer diameter, high pressure hose, low pressure hose, fold-flat hose]
entities_referenced: [Hose, Umbilical, LineType]
concepts_referenced: [mass per unit length, inner diameter, outer diameter, power law fit, empirical relationships]
related_pages: ["Hosesandumbilicals.md", "Linetypewizard.md"]
last_ingested: "2026-05-05"
---
# Hoses and umbilicals: Mass per unit length

## Summary
This page documents how the line type wizard derives mass per unit length for hoses and umbilicals from their diameter. For hoses, mass per metre is estimated as a function of inner diameter with separate formulae for high pressure, low pressure, and fold-flat types. For umbilicals, mass per metre is estimated as a function of outer diameter. Spread ranges (minimum and maximum of observed-to-fitted ratio) are given for high pressure hoses and umbilicals where data are available.

## Key Content

### Hoses

For each type of hose the mass per metre $m$ is estimated as a function of *inner* diameter:

\begin{equation}
    m = \begin{cases}
        0.7253\, I\!D\ \text{ te/m} &\text{for high pressure } (55\%-145\%) \\
        0.3642\, I\!D\ \text{ te/m} &\text{for low pressure } \\
        0.1844\, I\!D\ \text{ te/m} &\text{for fold-flat }
    \end{cases}
\end{equation}

### Umbilicals

For umbilicals, mass per metre $m$ is estimated as a function of *outer* diameter:

\begin{equation}
    m = 1.8\, O\!D^2 \text{ te/m } (35\%-170\%)
\end{equation}

## Cross-References
- Line type wizard: references [[Linetypewizard.md|line type wizard]]
- Mass data (in geometry, mass & expansion): references `Linetypes,Geometry,massexpansiondata.htm#LineTypeUnitMass`
- Hoses and umbilicals overview: references [[Hosesandumbilicals.md|hoses and umbilicals]]
