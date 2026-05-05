---
title: "Chain"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Chain.htm"
toc_path: "Modelling, data and results|Lines|Chain"
source_hash: "pages/39c2b6311d3c25ec04acefbbd024a2debce84eab.html"
topics: [chain, studlink, studless, anchor chain, mooring, line type properties, chain geometry, drag coefficients, added mass, stiffness]
entities_referenced: [Chain, LineType]
concepts_referenced: [chain geometry, nominal bar diameter, studlink chain, studless chain, drag coefficients, added mass coefficients, axial stiffness, bending stiffness, compression limited]
related_pages: ["Chain,Data.md", "Linetypewizard.md", "Linetypes,Data.md"]
last_ingested: "2026-05-05"
---
# Chain

## Summary
This page describes how to model chain in OrcaFlex using a line type with appropriate properties. Anchor chain is characterised by its nominal (bar) diameter $d$. The page provides a complete property table for both studless and studlink chain types, covering geometry (OD, ID, contact diameters), mass per unit length, axial and bending stiffness, drag coefficients, added mass coefficients, stress diameters, allowable stress, and friction coefficient. Links are provided to detailed derivation pages for each property.

## Key Content

### Overview

A chain can be modelled in OrcaFlex by a line type with its various properties set to suitable values. Anchor chain is characterised by its nominal (bar) diameter $d$.

*(Figure: Chain geometry)*

The properties of a line type to represent such a chain are given below. For the derivations of these values, click the name of the corresponding property.

### Chain Line Type Properties

| Property | Studless | Studlink |
|----------|----------|----------|
| OD | $1.80 d$ | $1.89 d$ |
| ID | 0 | 0 |
| Outer contact diameter | $3.35 d$ | $3.6 d$ |
| Inner contact diameter | ~ | ~ |
| Mass/length | $19.9 d^2$ | $21.9 d^2$ (te/m for $d$ in m) |
| Axial stiffness | $0.854{\times}10^8 d^2$ | $1.01{\times}10^8 d^2$ (kN for $d$ in m) |
| Bend stiffness | 0 | 0 |
| Compression is limited | yes | yes |
| Normal drag coefficient | $2.4$ | $2.6$ |
| Normal drag diameter | $d$ | $d$ |
| Axial drag coefficient | $1.15$ | $1.4$ |
| Axial drag diameter | $d/\pi$ | $d/\pi$ |
| Normal added mass coefficient | $1.0$ | $1.0$ |
| Axial added mass coefficient | $0.5$ | $0.5$ |
| Stress diameters | ~ | ~ |
| Allowable stress | ~ | ~ |
| Friction coefficient | typically 0.4 to 0.8 depending on the seabed (both types) |

## Cross-References
- Line types data form: references [[Linetypes,Data.md]]
- Chain outer, inner and contact diameters: references `Chain,Outer,innerandcontactdiameters.htm`
- Chain mechanical properties: references `Chain,Mechanicalproperties.htm`
- Chain axial and bending stiffness: references `Chain,Axialandbendingstiffness.htm`
- Chain drag: references `Chain,Drag.htm`
- Chain added mass: references `Chain,Addedmass.htm`
- Chain stress diameters and allowable stress: references `Chain,Stressdiametersandallowablestress.htm`
- Chain data (wizard input): references [[Chain,Data.md]]
