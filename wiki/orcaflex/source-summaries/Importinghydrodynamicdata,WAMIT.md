---
title: "Importing hydrodynamic data: WAMIT"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Importinghydrodynamicdata,WAMIT.htm"
toc_path: "Modelling, data and results|Vessels|Importing hydrodynamic data"
source_hash: "19026c92a818a7bed5a3739bf447318c68a6a833.html"
topics: [import, hydrodynamic data, WAMIT, .out file, non-dimensional, RAO, QTF, added mass, damping, stiffness, multibody, sea state RAOs, generalised modes]
entities_referenced: [Vessel Type]
concepts_referenced: [WAMIT import, non-dimensional data, re-dimensionalising, reference origins, RAO rotation convention, calculation methods, Haskind, diffraction, momentum conservation, pressure integration, control surface, full QTFs, Newman QTFs, added mass and damping, hydrostatic stiffness, mass and inertia, radii of gyration, sea state RAOs, multibody data, .1 file, generalised modes]
related_pages: ["Importinghydrodynamicdata.md", "Importinghydrodynamicdata,AQWA.md", "Importinghydrodynamicdata,OrcaWave.md"]
last_ingested: "2026-05-05"
---
# Importing hydrodynamic data: WAMIT

## Summary
This page provides detailed coverage of importing hydrodynamic data from WAMIT `.out` files into OrcaFlex. WAMIT data are almost all non-dimensional; re-dimensionalising uses WAMIT's length scale $L$ and the model values of $g$ and $\rho$. The page covers calculation method selection, units detection, reference frame determination, and the specific import handling of each data type (RAOs, QTFs, stiffness/added mass/damping, mass/inertia, sea state RAOs, multibody data). Numerous notes address edge cases including WAMIT RAO rotation conventions, momentum-conservation QTFs, incomplete full QTFs from pre-v6 WAMIT, and the separate `.1` multibody file.

## Key Content

### General
WAMIT outputs results to a text file with an `.out` extension. Data are almost all non-dimensional; the main exceptions are acceleration due to gravity $g$ and WAMIT's length scale $L$ used to non-dimensionalise.

### Choice of Calculation Methods
For some data types (load RAOs, Newman QTFs, full QTFs), WAMIT may offer results from different calculation methods. The **requested data** page lets you choose between available methods. In the example shown, load RAOs are present for the diffraction method only (Haskind disabled), and the control surface option is not available for Newman QTFs.

### Units
The length unit in the file is determined, if possible, from the value of $g$ and the knowledge that the unit of time is the second. If successful, OrcaFlex converts data from non-dimensional to the model units using WAMIT's length scale $L$ (converted to the length unit of the model) and the current values of $g$ and $\rho$, using the scaling factors defined in the WAMIT user manual. If the length unit cannot be determined, raw data are imported unscaled and a warning is issued.

### Vessel Axes and Reference Origins
You must ensure the vessel type centre of mass coordinates are set appropriately in OrcaFlex *before* importing WAMIT data.

Almost all WAMIT data (with momentum-conservation QTFs being the sole exception) have their reference origin at WAMIT's vessel origin. OrcaFlex deduces the position of this origin from the difference between centre of mass coordinates in the `.out` file and the OrcaFlex vessel type centre of mass.

In a WAMIT analysis with non-zero heel and trim, those angles should be entered as datum rotations for the OrcaFlex vessel type -- set *before* import.

WAMIT uses a horizontal reference frame; quantities needing OrcaFlex vessel axes (reference origins, phase origins, rotational inertia matrix, centre of buoyancy) are transformed using datum rotations.

OrcaFlex sets RAO origins, QTF origin, and added mass/damping origin to the coordinates of the WAMIT reference origin relative to the OrcaFlex vessel origin, with respect to OrcaFlex vessel axes.

In WAMIT, the phase origin is at the global origin. OrcaFlex determines RAO phase origins by: (i) expressing the WAMIT global origin relative to the WAMIT vessel origin (in body-fixed axes) using XBODY, YBODY, ZBODY and PHIBODY; (ii) adding the offset from WAMIT vessel origin to OrcaFlex vessel origin; (iii) using datum rotations to express the position using OrcaFlex vessel axes.

**Notes:**
- In some cases, WAMIT does not output the horizontal position of the centre of mass. If so, OrcaFlex will warn you, and you will need to set reference origins yourself.
- WAMIT includes capability to analyze generalised modes of body motion (beyond the normal six degrees of rigid-body translation and rotation). OrcaFlex is not able to import such data: your WAMIT model must contain only rigid bodies.

### RAOs
Displacement RAOs are imported straightforwardly. They are re-dimensionalised by multiplying by $L^k$, where $k=0$ for $i{=}1,2,3$ and $k=-1$ for $i{=}4,5,6$.

It is Orcina's understanding that the displacement RAO rotations reported by WAMIT should be interpreted as yaw-first, roll-last rotations about **original** axes.

WAMIT may calculate load RAOs in two ways: "Haskind" and "diffraction". If both are given, you may choose either. The re-dimensionalising factor for load RAOs is $\rho\,g\,L^k$, where $k = 2$ for $i{=}1,2,3$ and $k = 3$ for $i{=}4,5,6$.

RAO directions in OrcaFlex are relative to the vessel $x$-axis direction, determined by subtracting PHIBODY from each wave heading value given in WAMIT with respect to global axes.

### QTFs
Wave drift QTFs are re-dimensionalised with factor $\rho\,g\,L^k$, where $k = 1$ for $i{=}1,2,3$ and $k = 2$ for $i{=}4,5,6$. Directions are adjusted as for RAOs.

WAMIT may calculate Newman QTFs in different ways: Pressure integration, control surface, and momentum conservation. If multiple methods are present, you choose which to import.

Full QTFs (if included) can be calculated by WAMIT in two ways: direct and indirect. If both are present, you choose. If both difference-frequency and sum-frequency QTFs are present, you choose for each.

**Notes:**
- WAMIT outputs Newman QTFs for pairs of wave headings. OrcaFlex allows only uni-directional Newman QTFs, so imports only the data for which the two headings coincide. This restriction does not apply to full QTFs.
- WAMIT results for Newman QTFs obtained using **momentum conservation** are referred to WAMIT's global origin. OrcaFlex accounts for this and sets the QTF origin accordingly.
- WAMIT results for full QTFs are written in an incomplete form by versions of WAMIT earlier than version 6: the equal-period values are not written. OrcaFlex cannot therefore import a complete set of full QTF data from these files.
- WAMIT results for full QTFs are sometimes limited to a subset of periods and/or headings (usually to reduce run time by excluding physically-irrelevant QTFs). Any QTFs required by OrcaFlex for a complete interpolation grid and excluded from the WAMIT calculation will be populated with zero values.

### Stiffness, Added Mass and Damping
WAMIT outputs added mass and damping as a list of $(i,j)$ components. OrcaFlex enforces symmetry, importing only the upper right triangle. Components for which an $(i,j)$ value is not given are assumed to be zero. A warning is issued if matrices are significantly non-symmetric.

The non-dimensional WAMIT values for added mass $(a)$ and damping $(b)$ are scaled to dimensional values ($A$ and $B$ respectively):
$$
\begin{aligned}
    A_{ij} &= \rho L^k a_{ij} \\
    B_{ij} &= \rho L^k \omega\, b_{ij}
\end{aligned}
$$
where
- $k = 3$ for $i,j{=}1,2,3$
- $k = 4$ for $i{=}1,2,3,\ j{=}4,5,6$ or $i{=}4,5,6,\ j{=}1,2,3$
- $k = 5$ for $i,j{=}4,5,6$
- $\omega$ is the frequency in rad/s.

The heave, roll and pitch components of the hydrostatic stiffness matrix are imported.

The reference origin datum position is not reported by WAMIT; enter this value yourself.

Displaced volume is taken as the median of the three estimates given by WAMIT. Centre of buoyancy is imported if given in the WAMIT file.

### Mass and Inertia
Mass and moments of inertia may be imported if available, in one of two forms:
1. An explicit $6{\times}6$ inertia matrix -- imported directly.
2. Radii of gyration (for a free-floating vessel) -- OrcaFlex calculates the inertia matrix from the radii and displaced mass using the WAMIT formula.

OrcaFlex then transforms the inertia matrix according to the difference between WAMIT and OrcaFlex vessel origins, rotates it from diffraction frame to vessel axes if datum rotations are non-zero, and extracts mass and moments of inertia from the transformed matrix.

### Sea State RAOs
WAMIT sea state RAO data take the form of absolute values of sea surface elevation, pressure and fluid velocity. OrcaFlex requires velocity potential disturbance RAOs measured relative to the undisturbed wave, so converts the WAMIT data into disturbance RAOs as part of the import process.

If you import sea state RAOs for a multibody group, OrcaFlex will import sea state RAOs for each vessel type in the group.

### Multibody Data
WAMIT writes interacting multibody added mass and damping data to a separate file with the same name as the `.out` file but the suffix `.1`. If this file is present in the same folder, OrcaFlex imports the data and re-dimensionalises them using scaling factors and units from the `.out` file.

WAMIT also outputs interacting hydrostatic stiffness matrices, but OrcaFlex does not allow for this interaction. The hydrostatic stiffness data imported are from the `.out` file which do not include interaction effects.

**Notes:**
- Waves may be referred to by period or angular frequency in the `.1` file, contrasting with the `.out` file which always refers to waves by period. OrcaFlex determines the convention by reading the POTEN run summary in the `.out` file.
- WAMIT results for Newman QTFs using momentum conservation are for the *ensemble* slow drift motion of a multibody group as a whole. For a multibody WAMIT analysis, OrcaFlex is unable to import these collective momentum conservation QTF data.

## Cross-References
- [[Importinghydrodynamicdata.md|Importing hydrodynamic data]] -- general import process
- Generaldata.htm -- acceleration due to gravity, units
- Environment,Seadensitydata.htm -- nominal water density
- Vesseltypes,RAOs.htm -- displacement and load RAOs, RAO origins, RAO directions
- Vesseltypes,WavedriftandsumfrequencyQTFs.htm -- wave drift QTFs, QTF origin
- Vesseltypes,Stiffness,addedmassanddamping.htm -- added mass, damping, hydrostatic stiffness, displaced volume, centre of buoyancy, datum positions
- Vesseltypes,Structure.htm -- centre of mass, mass, moments of inertia
- Vesseltypes,SeastatedisturbanceRAOs.htm -- sea state RAOs
- Vesseltypes,Multibodydata.htm -- multibody data
- Vesseltheory,Vesselrotations.htm -- vessel rotations (RAO rotation convention)
- Vesseltheory,Framesofreference.htm -- diffraction and vessel frames
- Vesseltheory,Wavedriftandsumfrequencyloads.htm -- full QTF and Newman's approximation theory
