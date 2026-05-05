---
title: "Chain: Drag"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Chain,Drag.htm"
toc_path: "Modelling, data and results|Lines|Chain"
source_hash: "pages/d051960c5f27b5855544d2a3ffa5dfcc6c6bc5a6.html"
topics: [chain, drag coefficients, normal drag, axial drag, drag diameter, DNV OS E301, studlink, studless]
entities_referenced: [Chain, LineType]
concepts_referenced: [drag coefficient, normal drag coefficient, axial drag coefficient, normal drag diameter, axial drag diameter, bar diameter]
related_pages: ["Chain.md", "Linetypewizard.md"]
last_ingested: "2026-05-05"
---
# Chain: Drag

## Summary
This page describes how the line type wizard sets up the drag coefficients and drag diameters for chain in OrcaFlex, following the guidance of DNV OS E301, section 701. The wizard assigns distinct normal and axial drag coefficients for studless and studlink chains, with the normal drag diameter set to the bar diameter $d$ and the axial drag diameter set to $d/\pi$.

## Key Content

### Drag Coefficients and Diameters

The line type wizard sets up the drag coefficients and drag diameters for a chain following the guidance of DNV OS E301, section 701.

DNV OS E301 recommends the following values:

| Property | Studless | Studlink |
|----------|----------|----------|
| Normal drag coefficient | 2.4 | 2.6 |
| Normal drag diameter | $d$ | $d$ |
| Axial drag coefficient | 1.15 | 1.4 |
| Axial drag diameter | $d/\pi$ | $d/\pi$ |

Where $d$ is the bar diameter of the chain.

## Cross-References
- Line type wizard: references [[Linetypewizard.md|line type wizard]]
- Drag coefficients on the line types form: references `Linetypes,Dragliftdata.htm#LineTypeDrag`
- Drag diameters on the line types form: references `Linetypes,Dragliftdata.htm#LineTypeDragLiftDiameters`
- DNV OS E301: references `Referencesandlinks.htm#DNV-OS-E301`
- Bar diameter: references [[Chain.md|bar diameter]]
