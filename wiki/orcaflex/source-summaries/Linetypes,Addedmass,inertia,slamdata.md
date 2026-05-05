---
title: "Line types: Added mass, inertia, slam data"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linetypes,Addedmass,inertia,slamdata.htm"
toc_path: "Modelling, data and results|Lines|Line types"
source_hash: "pages/7a56f277a4b2085ca337f51d8190c9829046ee0f.html"
topics: [added mass, inertia coefficients, slam force, line types, hydrodynamic loads, variable data, ca, cm, water entry, water exit]
entities_referenced: [LineType, Line]
concepts_referenced: [added-mass-coefficients, inertia-coefficients, slam-force, variable-data, froude-krylov, sea-surface, seabed]
related_pages: ["Linetypes,Data.md", "Linetheory,Hydrodynamicandaerodynamicloads.md"]
last_ingested: "2026-05-05"
---
# Line types: Added mass, inertia, slam data

## Summary
This page documents the line type data for added mass coefficients, inertia coefficients, and slam force data in OrcaFlex. Added mass coefficients $C_\mathrm{a}$ are defined for normal ($x$ and $y$) and axial ($z$) flow, with the $x$ and $y$ values independently supporting constant or variable data (close to sea surface or close to seabed), while the $z$ coefficient must be constant. Inertia coefficients $C_\mathrm{m}$ follow a similar pattern but only allow constant values, with a special `~` value that invokes the Froude-Krylov plus added mass formulation. Slam force data governs the force applied as a line enters or exits the water, with separate values for entry and exit, each configurable as constant or variable with submergence.

## Key Content

### Added mass coefficients

The added mass coefficients $C_\mathrm{a}$ are defined for normal ($x$ and $y$-directions) and axial ($z$-direction) flow; the $x$ and $y$ values may be, independently of each other, constant or variable, while the $z$ coefficient must be constant. The variability may be defined either close to the sea surface or close to the seabed. Added mass effects are calculated using the displaced mass as the reference mass for each cylinder (either the instantaneous or the fully-submerged displacement is used, depending on the form of the data -- see the theory section for details). A value of ~ for the $y$ coefficient may be used, to mean 'same as the $x$ coefficient'.

### Inertia coefficients

The inertia coefficients $C_\mathrm{m}$ are defined in the same way as $C_\mathrm{a}$, for normal and axial directions, though only constant values are allowed. A value of ~ here, however, is allowed for both $x$ and $y$ coefficients and tells OrcaFlex to use the usual 'Froude-Krylov plus added mass' formulation for inertia: for a constant added mass coefficient $C_\mathrm{a}$, this is equivalent to setting the coefficient $C_\mathrm{m}$ to $1{+}C_\mathrm{a}$.

| | |
|---|---|
| **Note:** | Inertia coefficients are not specified for homogeneous pipe, but are internally set to '~'. |

### Slam force data

The slam force, as the line enters or exits the water, is determined by the slam force data. Separate values are required for water entry and water exit, and each can be set either to a constant slam coefficient value or to be variable with submergence relative to the surface. If a slam coefficient is zero then no slam force is applied for motion through the water surface in the corresponding direction.

Slam force results are available at each node on lines which have non-zero slam data.

## Cross-References
- [[Linetheory,Hydrodynamicandaerodynamicloads.md|Line theory: Hydrodynamic and aerodynamic loads]] -- added mass theory details
- [[Linetypes,Data.md|Line types: Data]] -- parent line types data form
- Variable data: references `Variabledata.htm` (for variable added mass close to sea surface or seabed)
- Slamming theory: references `Slammingtheory.htm` (constant and variable slam data)
- Line results, fluid loads (slam force results): references `Lineresults,Fluidloads.htm`
