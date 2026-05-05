---
title: "Morison elements"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Morisonelements.htm"
toc_path: "Modelling, data and results"
source_hash: "6db1c72c3ae610611d803d5d3f9fc9dd59c10908.html"
topics: [Morison elements, hydrodynamics, drag, added mass, fluid inertia, cylinders, vessels, 6D buoys]
entities_referenced: [Morison Element, Morison Element Type, Vessel, 6D Buoy]
concepts_referenced: [Morison elements, owner, element discretisation, sub-elements, drag diameters, hydrodynamic diameters, drag coefficients, added mass coefficients, fluid inertia coefficients, cross-flow principle, proportion wet, Reynolds number, normalised submergence, variable coefficients, wave calculation method, sea state disturbance]
related_pages: ["Morison'sequation.md", "Vessels.md", "6Dbuoys.md"]
last_ingested: "2026-05-05"
---
# Morison elements

## Summary
This page provides a comprehensive reference for Morison elements in OrcaFlex -- collections of cylinders rigidly attached to vessels or 6D buoys (the "owner") that attract hydrodynamic forces. It covers element geometry (position, orientation, length, segmentation), element type data (drag diameters, hydrodynamic diameters, drag coefficients, added mass coefficients, fluid inertia coefficients), and the detailed modelling of drag (cross-flow principle), added mass and fluid inertia forces including surface-piercing and variable-coefficient cases. Definitions of custom LaTeX macros used in the equations are included.

## Key Content

Morison elements are collections of cylinders which attract hydrodynamic forces. They can be rigidly attached to either a vessel or a 6D buoy, referred to as the *owner*. The functionality is identical for both types of owner.

Custom macros defined (hidden div): $\dn$, $\da$, $\CDx$, $\CDy$, $\CDz$, $\fD$, $\vn$, $\vr$, $\vx$, $\vy$, $\vz$, $\Cax$, $\Cay$, $\Caz$, $\Cmx$, $\Cmy$, $\Cmz$, $\fA$, $\af$, $\ae$, and components thereof.

### Morison Element Data

**Element type**: holds the hydrodynamic forces data and drawing data.

**Position and orientation**: The **position** defines end A location relative to the owner's origin, with respect to owner axes. The element $z$-axis (pointing from end A toward end B along the cylinder axis) is defined by azimuth and declination angles. The $x$-axis and $y$-axis are the normal directions, defined by the **gamma** angle.

**Length, $L$**: The element length.

**Number of segments, $N$**: The element is discretised into $N$ sub-elements of length $l=L/N$.

### Morison Element Type Data

**Drag diameters**: The normal drag diameter $\dn$ and axial drag diameter $\da$. If $\da$ is set to ~ then $\dn$ is used.

**Drag coefficients**: $\CDx$, $\CDy$, $\CDz$ with respect to element local axes. $\CDz$ is constant; $\CDx$, $\CDy$ may be a fixed constant or vary with Reynolds number. Often $\CDy$ can be set to ~ to mean 'same as $\CDx$'.

**Hydrodynamic diameters**: Normal $h_n$ and axial $h_a$ (if ~, $h_n$ is used). Entirely independent from drag diameters. Used to define the element volume (as circle areas). A cross-section area can be input directly instead, and $h_n$ will update with the corresponding circle diameter.

**Added mass coefficients**: $\Cax$, $\Cay$, $\Caz$. $\Caz$ is constant; $\Cax$, $\Cay$ may be constant or vary with normalised submergence. $\Cay$ can be ~ ('same as $\Cax$').

**Fluid inertia coefficients**: $\Cmx$, $\Cmy$, $\Cmz$. Can be explicit constant values or ~. ~ instructs OrcaFlex to calculate using $\Cm = 1 + \Ca$. If the referenced added mass coefficient is variable, the fluid inertia coefficient will also vary.

### Modelling
Each element is discretised into $N$ sub-elements. Hydrodynamic forces are calculated separately for each sub-element and applied at its centre.

**Submergence**: For elements piercing the sea surface, proportion wet $p\urm{w}$ is calculated using the same method as for lines, with circumference determined by $h_n$.

**Drag calculation**: Uses the cross-flow principle. The fluid velocity $\vr$ relative to the sub-element is split into normal ($\vn$) and axial ($\vz$) components. The drag force for a sub-element:
$$\begin{aligned}
    \fDx &= \tfrac12\ p\urm{w} \rho\ \dn l\ \CDx \vx \lvert\vn\rvert \\
    \fDy &= \tfrac12\ p\urm{w} \rho\ \dn l\ \CDy \vy \lvert\vn\rvert \\
    \fDz &= \tfrac12\ p\urm{w} \rho\ \pi\da l\ \CDz \vz \lvert\vz\rvert
\end{aligned}$$
where $\rho=$ fluid density, $p\urm{w}=$ proportion wet, and $\fD = (\fDx,\fDy,\fDz)$ in element local coordinates.

**Added mass and fluid inertia**: For constant coefficients:
$$\begin{aligned}
    \fAx &= \Cmx\Delta\ \afx - \Cax\Delta\ \aex \\
    \fAy &= \Cmy\Delta\ \afy - \Cay\Delta\ \aey \\
    \fAz &= \Cmz\Delta\ \afz - \Caz\Delta\ \aez
\end{aligned}$$
where $\fA$ is the added mass force, $\Delta$ is the mass of fluid displaced by the sub-element (displaced volume from $h_n$, $h_a$), $\af$ is fluid acceleration relative to earth, $\ae$ is sub-element acceleration relative to earth.

For constant coefficients, $\Delta$ is the instantaneous displaced mass accounting for surface piercing via proportion wet. When $\Cm = 1 + \Ca$, the contribution from '1' uses constant coefficient and instantaneous displaced mass.

When $\Ca$ is variable (explicitly or via $\Cm = 1 + \Ca$), the displaced mass $\Delta$ is taken from the total reference volume -- proportion wet is not used. Force variation due to proportion wet is assumed accounted for as part of the variable coefficient data source.

**Wave kinematics**: The fluid kinematics and surface elevation account for the wave calculation method and disturbance vessel (if any) specified by the owner. For elements attached to a vessel, which do not support a choice of wave calculation method or disturbance vessel, wave kinematics are always calculated at the element's instantaneous position (exact) in the undisturbed sea state.

## Cross-References
- [[Morison'sequation.md|Morison's equation]] -- the underlying hydrodynamic theory
- [[Vessels.md|Vessels]] -- possible owners of Morison elements
- [[6Dbuoys.md|6D buoys]] -- possible owners of Morison elements
- Directionconventions.htm -- azimuth and declination conventions
- Variabledata.htm -- variable data for coefficients
- Environment,Seadata.htm -- Reynolds number calculation
- Slammingtheory.htm -- normalised submergence
- Linetheory,Interactionwiththeseasurface.htm -- proportion wet method
- Environment,Wavecalculation.htm -- wave calculation methods
- Vesseltypes,SeastatedisturbanceRAOs.htm -- sea state disturbance
