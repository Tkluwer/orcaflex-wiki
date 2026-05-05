---
title: "Rope/wire: Mass per unit length"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Ropewire,Massperunitlength.htm"
toc_path: "Modelling, data and results|Lines|Rope/wire"
source_hash: "pages/e6d4ece0504073abcc9d6de796d354c3c4f69eca.html"
topics: [rope, wire, mass per unit length, nylon, polyester, polypropylene, fibre core, wire core, catalogue data, Marlow Ropes, nominal diameter]
entities_referenced: [Ropewire, LineType]
concepts_referenced: [mass per unit length, nominal diameter, statistical fitting, Marlow Ropes catalogue]
related_pages: ["Ropewire.md", "Ropewire,Outer,innerandcontactdiameters.md", "Linetypewizard.md"]
last_ingested: "2026-05-05"
---
# Rope/wire: Mass per unit length

## Summary
This page provides the mass per unit length expressions used by the line type wizard for ropes and wires in OrcaFlex. The expressions are derived from manufacturers' catalogue data using simple statistical analysis. Values are given for all five rope/wire construction types: nylon (8-strand multiplait), polyester (8-strand multiplait), polypropylene (8-strand multiplait), 6x19 wire with fibre core, and 6x19 wire with wire core. All are expressed as functions of the nominal diameter $d$ in metres, yielding mass in te/m.

## Key Content

### Mass per Unit Length Formulae

Nominal rope diameter and nominal mass are available from catalogue data for a variety of rope constructions. A simple statistical analysis of these leads to the following expressions for the mass per unit length, $m$:

\begin{equation}
    m = \begin{cases}
        0.6476 d^2 \text{ te/m} & \text{for nylon ropes}\\
        0.7978 d^2 \text{ te/m} & \text{for polyester ropes}\\
        0.4526 d^2 \text{ te/m} & \text{for polypropylene ropes}\\
        3.6109 d^2 \text{ te/m} & \text{for wire ropes with fibre core}\\
        3.9897 d^2 \text{ te/m} & \text{for wire ropes with wire core}
    \end{cases}
\end{equation}

## Cross-References
- Line type wizard: references [[Linetypewizard.md|line type wizard]]
- Mass data on the line types form: references `Linetypes,Geometry,massexpansiondata.htm#LineTypeUnitMass`
- Rope/wire outer diameter (uses mass for buoyancy calculation): references [[Ropewire,Outer,innerandcontactdiameters.md]]
