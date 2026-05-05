---
title: "Rope/wire: Outer, inner and contact diameters"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Ropewire,Outer,innerandcontactdiameters.htm"
toc_path: "Modelling, data and results|Lines|Rope/wire"
source_hash: "pages/9c914ade83746252494f5fefd327291232925da4.html"
topics: [rope, wire, outer diameter, inner diameter, contact diameter, effective diameter, buoyancy, nominal diameter, displaced volume, average material density, nylon, polyester, polypropylene, fibre core, wire core]
entities_referenced: [Ropewire, LineType]
concepts_referenced: [outer diameter, inner diameter, contact diameter, effective diameter, nominal diameter, buoyancy, displaced volume, average material density]
related_pages: ["Ropewire.md", "Ropewire,Data.md", "Ropewire,Massperunitlength.md", "Linetypewizard.md"]
last_ingested: "2026-05-05"
---
# Rope/wire: Outer, inner and contact diameters

## Summary
This page describes how the line type wizard sets up the outer, inner, and contact diameters for ropes and wires in OrcaFlex. The inner diameter is set to zero for all types. The contact diameters are unset ('~') for all types. The outer diameter is an effective diameter, derived by equating the line type's displaced volume to the estimated displaced volume of the actual rope/wire (using mass per unit length and average material density). Importantly, this effective OD is less than the nominal diameter because of gaps between fibres. Average material densities are provided for all five construction types.

## Key Content

### Outer Diameter

The line type outer diameter, $O\!D$, is given in terms of the specified nominal diameter $d$ as:

\begin{equation}
    O\!D = \begin{cases}
        0.85 d \text{ m} & \text{for nylon ropes}\\
        0.86 d \text{ m} & \text{for polyester ropes}\\
        0.80 d \text{ m} & \text{for polypropylene ropes}\\
        0.82 d \text{ m} & \text{for wire ropes with fibre core}\\
        0.80 d \text{ m} & \text{for wire ropes with wire core}
    \end{cases}
\end{equation}

This outer diameter is an *effective* diameter that gives the line type a displaced volume per unit length corresponding to the estimated displaced volume per unit length of the actual rope/wire. The line type thus has the appropriate buoyancy. Note that this effective diameter is less than the given nominal rope diameter, because there are gaps between the fibres and so not all of the specified nominal diameter contributes to buoyancy.

The above formulae for the line type OD were obtained by equating the line type displaced volume per unit length, $\pi O\!D^2/4$, to the displaced volume per metre, $m/\rho$, where $m$ is the rope/wire mass per unit length and $\rho$ the average density of the material.

### Average Material Densities

The following average material densities $\rho$ (in te/m$^3$) were assumed:

| Material | Density (te/m$^3$) |
|----------|---------------------|
| Nylon | 1.14 |
| Polyester | 1.38 |
| Polypropylene | 0.91 |
| Wire with fibre core | 6.87 |
| Wire with wire core | 7.85 |

The average material density for the wire with fibre core was estimated by assuming a ratio of 6:1 between the wire and fibre volume, with the fibre taken to have the same density as (fresh) water.

### Inner Diameter

The inner diameter is set to zero for all rope construction types.

### Contact Diameters

The contact diameters are set to ~ for all rope construction types.

## Cross-References
- Line type wizard: references [[Linetypewizard.md|line type wizard]]
- Outer and inner diameters on line types form: references `Linetypes,Geometry,massexpansiondata.htm#LineTypeDiameters`
- Nominal diameter: references [[Ropewire,Data.md]]
- Mass per unit length (used in OD derivation): references [[Ropewire,Massperunitlength.md]]
