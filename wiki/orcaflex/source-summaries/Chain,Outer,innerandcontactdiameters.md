---
title: "Chain: Outer, inner and contact diameters"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Chain,Outer,innerandcontactdiameters.htm"
toc_path: "Modelling, data and results|Lines|Chain"
source_hash: "pages/9ff89c39a5a485f5b75f11e95f96135d610fac3f.html"
topics: [chain, outer diameter, inner diameter, contact diameter, equivalent diameter, studlink, studless, chain geometry]
entities_referenced: [Chain, LineType]
concepts_referenced: [outer diameter, inner diameter, contact diameter, equivalent diameter, volume per metre, steel density, chain link envelope diameter]
related_pages: ["Chain.md", "Chain,Mechanicalproperties.md", "Linetypewizard.md"]
last_ingested: "2026-05-05"
---
# Chain: Outer, inner and contact diameters

## Summary
This page describes how the line type wizard sets up the outer, inner, and contact diameters for chain in OrcaFlex. The effective outer diameter is derived by equating the volume per metre (from mass and steel density) to the cylindrical cross-sectional area expression. The inner diameter is set to zero. The outer contact diameter is set to the chain link envelope diameter, and the inner contact diameter is unset ('~').

## Key Content

### Outer Diameter

The effective outer diameter of the line type representing the chain is obtained using a similar argument to that deployed in obtaining the overall length of bar per link, and with the same notation: see [[Chain,Mechanicalproperties.md#DerivedData|derived data]]. Firstly, note that the volume per metre $V$ can be expressed both as:

\begin{equation} \label{V_mass}
    V = \frac{m}{\rho_\mathrm{s}}
\end{equation}

and as:

\begin{equation} \label{V_geom}
    V = \pi\, O\!D^2 / 4
\end{equation}

where $O\!D$ is the equivalent diameter of a line with constant cross section along its length. Equating expressions (\ref{V_mass}) and (\ref{V_geom}) gives us:

\begin{equation} \label{v_mass}
    O\!D = \sqrt{\frac{4m}{\pi\rho_{\mathrm{s}}}} =
        \begin{cases}
            1.80 d \text{ m} & \text{(studless)} \\
            1.89 d \text{ m} & \text{(studlink)}
        \end{cases}
\end{equation}

### Inner Diameter

The inner diameter is set to zero.

### Outer Contact Diameter

The outer contact diameter is set to the chain link envelope diameter:

\begin{equation}
    \text{contact diameter} =
        \begin{cases}
            3.35 d \text{ m} & \text{(studless)} \\
            3.60 d \text{ m} & \text{(studlink)}
        \end{cases}
\end{equation}

### Inner Contact Diameter

The inner contact diameter is set to '~'.

## Cross-References
- Line type wizard: references [[Linetypewizard.md|line type wizard]]
- Chain overview (chain link envelope diameter): references [[Chain.md]]
- Chain mechanical properties (derived data, mass): references [[Chain,Mechanicalproperties.md#DerivedData]]
