---
title: "Line types: Drag & lift data"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linetypes,Dragliftdata.htm"
toc_path: "Modelling, data and results|Lines|Line types"
source_hash: "pages/8c26f84487ee9fc865c1b25fbd2e1896bd02b8a9.html"
topics: [drag coefficients, lift coefficients, drag diameters, lift diameters, line types, Reynolds number, variable data, ESDU 80025, wake interference, VIV]
entities_referenced: [LineType, Line]
concepts_referenced: [drag-coefficients, lift-coefficients, drag-lift-diameters, reynolds-number, variable-data, cross-flow-drag, wake-interference, viv, esdu-80025]
related_pages: ["Linetypes,Data.md", "Linetypes,Geometry,massexpansiondata.md", "Linetheory,Hydrodynamicandaerodynamicloads.md"]
last_ingested: "2026-05-05"
---
# Line types: Drag & lift data

## Summary
This page documents the drag and lift data on the line type data form. Drag coefficients are defined for normal ($x$, $y$) and axial ($z$) directions, with the $z$ coefficient being constant and the $x$ and $y$ coefficients supporting constant values or variable data (varying with Reynolds number, height above seabed, or both). Lift coefficients support the same variability forms. The page provides typical drag coefficient values for circular cylinders across Reynolds number ranges, guidance on surface roughness and VIV effects, and axial drag coefficient recommendations based on ESDU data. Drag/lift diameters control the reference areas for drag and lift calculations, defaulting to the outer diameter.

## Key Content

$$\newcommand{\Ct}{C\urm{t}}$$

### Drag coefficients

Drag coefficients are given for the normal ($x$ and $y$) directions and axial $(z)$ direction. The $z$ coefficient is constant, while the $x$ and $y$ coefficients may take, independently, the form of:

1. a fixed constant value
2. a value that varies with Reynolds number
3. a value that varies with height above seabed
4. a value that varies with both Reynolds number and height above seabed

The $x$ and $y$ coefficients often take the same value; this can be indicated conveniently by setting ~ for the $y$ coefficient, to mean 'same as the $x$ coefficient'. OrcaFlex also offers a choice, on the line data form, of formulation of the way in which drag force components vary with the incidence angle.

If wake interference effects are being modelled for a given line, then these normal drag coefficients represent the *undisturbed* drag coefficients: the drag force will be calculated based on a drag coefficient modified according to the wake model used.

Full details of the drag calculation are given in the line theory section.

### Typical drag coefficient values

For circular cylinders, the drag coefficient for normal flow depends on Reynolds number $\Reyn$ and surface finish. For values of $\Reyn$ between 2e4 and 3e5 the drag coefficient takes the value 1.2 and is independent of surface roughness. $\Reyn$ values below this range are unlikely to occur in practice. For values of $\Reyn$ greater than 3e5, the drag coefficient is strongly dependent on both $\Reyn$ and surface roughness.

For very smooth cylinders the drag coefficient falls rapidly to 0.28 at $\Reyn$ of about 6e5 before recovering to a value of 0.5 for $\Reyn$ values above 2e6. For rough cylinders the effect is less marked, but remains significant.

In view of this behaviour, the use of variable data for normal drag coefficients is strongly recommended. OrcaFlex will then use the value of drag appropriate to the instantaneous local value of Reynolds number throughout the simulation.

The functional form of this dependence is well documented in the open literature and also in proprietary data sources, such as ESDU 80025. Note that some of these sources take account of the effect of the amount of turbulence in the incoming flow by defining an *effective* Reynolds number, so care is needed to ensure that the data are presented in a form that is consistent with the definition of Reynolds number used by OrcaFlex.

The above values apply where vortex-induced vibration (VIV) is expected to be negligible. If significant VIV is anticipated, then drag coefficients may be increased significantly. If this is the case, a more detailed VIV analysis should be carried out.

*Axial* drag results from skin friction only. In subcritical flow $(\Reyn \lt 3.8\text{E}5)$, the drag coefficient for axial flow, $\Ct$, is 0.008 for a smooth cylinder and 0.011 for a rough cylinder, based on ESDU data. At higher $\Reyn$, ESDU suggest that skin friction may be neglected, i.e. $\Ct{=}0$. In practice, axial drag is often negligible and $\Ct{=}0$ is therefore often acceptable.

Both Reynolds number and drag coefficient are available as time history results.

### Lift coefficient

Used in the calculation of lift force, which acts in the direction normal to the line axis and in the plane of that axis and the seabed normal. The coefficient may take the form of:

1. a fixed constant value
2. a value that varies with Reynolds number
3. a value that varies with height above seabed
4. a value that varies with both Reynolds number and height above seabed

For further details see the theory on lift force calculation.

### Drag / lift diameters

These diameters are used when calculating drag area and lift area. They are also used in wake interference and VIV modelling if the VIV diameter is '~'. A drag diameter of ~ tells OrcaFlex to use the value of the outer diameter.

| | |
|---|---|
| **Note:** | OrcaFlex calculates the normal drag / lift area as $d_\mathrm{n} l$ and the axial drag area as $\pi d_\mathrm{a} l$ where $d_\mathrm{n}$ is the normal drag / lift diameter, $d_\mathrm{a}$ the axial diameter and $l$ the element length. Note that different programs handle these calculations in different ways: it is common for programs to use a single drag / lift area for both normal and axial flow, and some other programs do not include the factor of $\pi$ in the axial drag area. You must take care when comparing or transferring these data between different programs. |

## Cross-References
- [[Linetypes,Data.md|Line types: Data]] -- parent line types data form
- [[Linetypes,Geometry,massexpansiondata.md|Line types: Geometry, mass & expansion data]] -- outer diameter default
- [[Linetheory,Hydrodynamicandaerodynamicloads.md|Line theory: Hydrodynamic and aerodynamic loads]] -- drag and lift force theory
- Variable data: references `Variabledata.htm` (variable drag/lift coefficients)
- Environment, sea data (Reynolds number calculation): references `Environment,Seadata.htm`
- Line data, fluid loads (drag formulation, wake interference): references `Linedata,Fluidloads.htm`
- VIV analysis: references `VIVanalysis.htm`
- Time domain models (VIV diameter): references `Timedomainmodels.htm`
- Line results, fluid loads (Reynolds number and drag/lift coefficient results): references `Lineresults,Fluidloads.htm`
- Results, time history and XY graphs: references `Results,TimehistoryandXYgraphs.htm`
- References and links (ESDU 80025): references `Referencesandlinks.htm`
