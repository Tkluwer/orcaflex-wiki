---
title: "Chain: Added mass"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Chain,Addedmass.htm"
toc_path: "Modelling, data and results|Lines|Chain"
source_hash: "pages/2ed35ecfd14148d85df2e0d683a00a3f0148c7a7.html"
topics: [chain, added mass, added mass coefficients, normal added mass, axial added mass, Bureau Veritas NR 493, studlink, studless]
entities_referenced: [Chain, LineType]
concepts_referenced: [added mass, added mass coefficient, normal added mass, axial added mass, displaced fluid volume]
related_pages: ["Chain.md", "Linetypewizard.md"]
last_ingested: "2026-05-05"
---
# Chain: Added mass

## Summary
This page describes how the line type wizard sets up the added mass coefficients for chain in OrcaFlex. The added mass term accounts for the extra impulse required to displace water when a submerged line is accelerated. For the normal direction, the coefficient $\C{an}$ is taken as 1.0 (same as a circular cylinder). For the axial direction, $\C{aa}$ is taken as 0.5, following Bureau Veritas NR 493 guidance. Both values apply identically to studless and studlink chains.

## Key Content

### Added Mass Formulation

When a line is accelerated in water it requires an impulse in excess of that needed to achieve the same acceleration in air, due to the extra force required to displace the water in the vicinity of the submerged part of the line. This is represented by the added mass term, which is proportional to the volume of displaced fluid $V$

\begin{equation}
    \text{Added mass} = \Ca\ \rho\ V
\end{equation}

where $\rho$ is the density of water.

The parts of a line displacing the fluid are said to attract added mass. For asymmetrical bodies the parts attracting added mass will differ in different directions, so we consider the normal and axial directions separately.

### Normal Added Mass Coefficient

For a circular cylinder in flow normal to its axis, the added mass coefficient $\C{an}$ takes the value 1.

The situation for a chain is more complicated as, for flow normal to a link, parts of the link are shielded from the flow but there is also some entrapped water within each edge-on link. An accurate calculation is highly problematic, and seems unlikely to give a value for the normal added mass coefficient very different to 1.0. Hence we assume, for the normal coefficient:

\begin{equation}
    \C{an} = 1.0
\end{equation}

### Axial Added Mass Coefficient

For the axial added mass coefficient, we refer to Bureau Veritas NR 493, Classification of Mooring Systems for Permanent Offshore Units, section 3, table 2, and take:

\begin{equation}
    \C{aa} = 0.5
\end{equation}

## Cross-References
- Line type wizard: references [[Linetypewizard.md|line type wizard]]
- Added mass coefficients on the line types form: references `Linetypes,Addedmass,inertia,slamdata.htm#LineTypeAddedMass`
- Bureau Veritas NR 493: references `Referencesandlinks.htm#BVNR493`
