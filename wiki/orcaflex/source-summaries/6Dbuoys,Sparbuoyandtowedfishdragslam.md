---
title: "6D buoys: Spar buoy and towed fish drag & slam"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/6Dbuoys,Sparbuoyandtowedfishdragslam.htm"
toc_path: "Modelling, data and results|6D buoys"
source_hash: "adc50ef1a831aeeff362790f7a715a8985171d57.html"
topics: [6d-buoys, spar-buoys, towed-fish, drag, drag-forces, drag-moments, slam, water-entry, water-exit, munk-moment, cross-flow-principle]
entities_referenced: [Spar Buoy, Towed Fish, Lumped Buoy, 6D Buoy]
concepts_referenced: [Munk moment, drag forces, drag moments, drag area moments, cross-flow principle, slam force, water entry, water exit, proportion wet, aerodynamic drag, calibration]
related_pages: ["6Dbuoys.md", "6Dbuoys,Modellingasurface-piercingbuoy.md", "6Dbuoys,Sparbuoyandtowedfishaddedmassanddamping.md", "6Dbuoytheory,Sparbuoyandtowedfishdrag.md", "6Dbuoytheory,Slamforce.md", "6Dbuoys,Results.md", "Environment,Winddata.md", "Linetheory,Hydrodynamicandaerodynamicloads.md"]
last_ingested: "2026-05-05"
---
# 6D buoys: Spar buoy and towed fish drag & slam

## Summary
This page covers the drag force and moment data, Munk moment, and slam/water exit force data for spar buoys and towed fish. Drag loads are calculated using the cross-flow principle with separate normal and axial components. Two approaches to setting drag data are described: calibration against real-world results (recommended for CALM and discus buoys) and using literature values. Slam forces for water entry and exit can be modelled with constant or variable coefficients, with associated waterplane slam areas.

## Key Content

### Munk moment coefficient

Slender bodies in near-axial flow experience a destabilising moment called the Munk moment. This effect can be modelled by specifying a non-zero Munk moment coefficient.

### Normal drag area calculated from geometry

If this option is checked then the normal drag area for each cylinder is calculated directly from the cylinder geometry as the product of outer diameter and cylinder length. If not checked, the normal drag area must be defined explicitly.

### Drag forces and moments

Drag loads are the hydrodynamic and aerodynamic loads that are proportional to the square of fluid velocity relative to the cylinder.

**Note**: Aerodynamic drag is only included if the **include wind loads on 6D buoys** option is enabled in the environment data.

The drag forces are calculated on each cylinder by the cross-flow principle: the relative velocity is split into normal and axial components, and these components, together with the drag areas and coefficients, determine the normal and axial components of the drag force.

Drag forces are specified by giving separate **drag area** and **drag coefficient** values for flow in the normal direction (local $x$ and $y$-directions) and the axial direction (local $z$-direction). The drag area is a reference area that multiplies the drag coefficient in the drag force formula. Any positive drag area can be used, so long as the drag coefficient is consistent with that reference area.

Drag moments are specified similarly, except that the reference drag area is replaced by a reference **area moment**. This and the drag coefficient are multiplied together in the drag moment formula.

### Setting the data

Two methods are available:

**Method 1 -- Calibration against real results**: Set the OrcaFlex data to get the best possible match with real-world results (e.g. from model tests or full scale measurements). This is the most accurate method, recommended for CALM and discus buoys in particular. Because the drag area and drag coefficient are simply multiplied together, fix one value and adjust the other. For example, set the axial drag coefficient to 1 and adjust the axial drag area until the heave response decay rate matches test results.

**Method 2 -- Literature values**: Set data using values derived from theory and/or given in the literature. For drag forces, set drag areas to the projected cylinder area exposed to drag in each direction, and base coefficients on literature values (Barltrop & Adams 1991, Hoerner 1965, DNV-RP-C205).

**Important**: The drag area specified should be the total projected area exposed to drag when the buoy is **fully submerged**, since OrcaFlex calculates and allows for the proportion wet. For a simple cylinder of diameter $d$ and length $l$, the total projected drag area is $dl$ for the normal direction and $\pi d^2/4$ for the axial direction. If the buoy has attachments that will experience drag, their areas must be included.

For moments: set drag area moments to the third absolute moments of projected area exposed to drag in the direction concerned, and drag moment coefficients based on literature values.

### Slam/water exit force

The slam force as the buoy enters or exits the water can be modelled by defining non-zero **slam data**. Separate values are given for water entry and water exit, and each can be set either to a constant slam coefficient value or to be variable with submerged depth.

The constant coefficient case requires an associated waterplane **slam area**. For spar buoys and towed fish, this is calculated by OrcaFlex as the instantaneous water plane area. Lumped buoys, however, do not have a defined geometry so this cannot be calculated: the user must specify this value.

If a slam coefficient is zero then no slam force is applied for motion in the corresponding direction. If both water entry and exit slam coefficients are zero then the slam force results will not be available.

## Cross-References

- [[6Dbuoys.md|6D buoys]] -- parent entity
- [[6Dbuoys,Modellingasurface-piercingbuoy.md|Modelling a surface-piercing buoy]] -- calibration approach for CALM buoys
- [[6Dbuoys,Sparbuoyandtowedfishaddedmassanddamping.md|Spar buoy added mass and damping]] -- related damping and added mass data
- [[6Dbuoytheory,Sparbuoyandtowedfishdrag.md|Theory: spar buoy drag]] -- drag force and moment formulae
- [[6Dbuoytheory,Slamforce.md|Theory: slam force]] -- theoretical background on slam
- [[6Dbuoys,Results.md|6D buoy results]] -- slam force results
- [[Environment,Winddata.md|Wind data]] -- including wind loads on 6D buoys
- [[Linetheory,Hydrodynamicandaerodynamicloads.md|Line theory: hydrodynamic loads]] -- cross-flow principle reference
