---
title: "Vortex tracking (2) model"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vortextracking(2)model.htm"
toc_path: "VIV analysis|Time domain models|Vortex tracking models"
source_hash: "0d3cafd0cc64944a187a0700908ac6562529acf7.html"
topics: ["VIV", "vortex-tracking", "time-domain", "coalescing", "mutual-nearest-neighbour"]
entities_referenced: ["Line"]
concepts_referenced: ["VIV", "vortex-tracking", "vortex-tracking-2", "coalescing", "mutual-nearest-neighbour", "coalescing-separation", "coalescing-threshold", "constant-time-step"]
related_pages: ["Vortextrackingmodels.md", "Vortextracking(1)model.md", "Vortextrackingmodels,Dataandresults.md", "Timedomainmodels.md"]
last_ingested: "2026-05-05"
---
# Vortex tracking (2) model

## Summary
This page describes the vortex tracking (2) model, a simplified variant of the vortex tracking (1) model. It shares common features with model 1 but differs in four key ways: it uses a constant time step (equal to the simulation outer time step), does not use sheet detachment to separate vortices, does not use entrainment or re-discretisation, and instead uses a coalescing algorithm based on mutually nearest neighbours. The coalescing algorithm is described in full detail, including the separation-dependent coalescing criterion and the formulae for the coalescing separation distance $s\urm{c}$ which restricts coalescing near the disc but encourages it further away.

## Key Content

The vortex tracking (2) model is a simplified variant of the vortex tracking (1) model. It shares many common features with model 1, and differs in the following ways:

1. It uses a constant time step, equal to the simulation outer time step.
2. It does not use sheet detachment to separate the vortices coming from one side of the disc into separate sheets.
3. It does not use entrainment, nor re-discretisation to keep the vortices at equally spaced arc lengths along the sheet.
4. It uses a coalescing algorithm to control the number of vortices.

### Coalescing
To keep down the number of vortices being tracked, model 2 tries, at each time step, to coalesce pairs of vortices that have come very close to each other.

At each time step the model finds, for each vortex, the nearest neighbouring vortex. If two vortices are each other's nearest neighbours then they are called *mutually nearest neighbours*, and such a pair are considered for possible coalescing into one.

A pair of mutually nearest neighbours are coalesced if their separation is less than $s\urm{c}$, where $s\urm{c}$ is a coalescing separation that depends on the distance $d$ from the two vortices to the disc surface. $s\urm{c}$ is given by:

$$s\urm{c} = \begin{cases}
    \lambda r \quad &\text{if }d\leq 2r \\
    \lambda r \left(\dfrac{d}{2r}\right)^2 \quad &\text{if }d\gt 2r
\end{cases}$$

where $r$ is the disc radius and $\lambda$ one of the user-defined coalescing thresholds. Which threshold is used depends on whether the two vortices are of the same sign or opposite signs.

These formulae for $s\urm{c}$ mean that the data define, in disc radius units, the coalescing separation for vortices that are within 2 disc radii of the disc surface; for vortices further away, the coalescing separation increases according to the square of the distance from the disc surface. The aim of this is to restrict coalescing near to the disc but encourage it once the vortices have convected significantly away from the disc.

If the two vortices are coalesced then they are replaced by one vortex whose strength is the sum of their signed strengths and which is placed at their centroid of absolute vorticity.

## Cross-References
- [[Vortextrackingmodels.md|Vortex tracking models]] -- parent topic; common features of both models
- [[Vortextracking(1)model.md|Vortex tracking (1) model]] -- the more detailed model, with sheet detachment and entrainment
- [[Vortextrackingmodels,Dataandresults.md|Vortex tracking models: Data and results]] -- coalescing thresholds, creation clearance, and decay model
- [[Timedomainmodels.md|Time domain models]] -- outer time step definition
