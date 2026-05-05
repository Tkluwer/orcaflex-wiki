---
title: "Importing hydrodynamic data: OrcaWave"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Importinghydrodynamicdata,OrcaWave.htm"
toc_path: "Modelling, data and results|Vessels|Importing hydrodynamic data"
source_hash: "1bab194922b3b1a94a32e83916bfe2e516c3a433.html"
topics: [import, hydrodynamic data, OrcaWave, .owr file, vessel type, diffraction, Morison elements, links, drawing, symmetry]
entities_referenced: [Vessel Type, Morison Element, Link]
concepts_referenced: [OrcaWave import, .owr binary file, opening .owr files directly, calculation method selection, reference origins, phase origins, momentum conservation QTFs, panel pressure, vessel axes, datum rotations, inertia matrix]
related_pages: ["Importinghydrodynamicdata.md", "Importinghydrodynamicdata,AQWA.md", "Importinghydrodynamicdata,WAMIT.md", "Morison'sequation.md"]
last_ingested: "2026-05-05"
---
# Importing hydrodynamic data: OrcaWave

## Summary
This page covers importing hydrodynamic data from OrcaWave `.owr` binary files into OrcaFlex. OrcaWave files can be opened directly in OrcaFlex (creating vessels and vessel types automatically) or imported into existing vessel types. The page details the unique features of OrcaWave import: choice of calculation methods, automatic detection of body origins and datum rotations, handling of Morison elements and links from the OrcaWave model, and special considerations for momentum-conservation quadratic loads.

## Key Content

### Overview
OrcaWave outputs its results to a binary file with an `.owr` extension. Unlike AQWA and WAMIT files, `.owr` files can be opened directly in OrcaFlex via the file menu, in addition to being imported into existing vessel types via the standard import process.

### Opening OrcaWave Files in OrcaFlex
When OrcaFlex opens an `.owr` file, it detects which bodies are in the OrcaWave model and creates appropriate vessels and vessel types. It also sets:

1. The units system
2. The water depth (assuming finite; if OrcaWave used *Infinity*, a warning is raised)
3. Vessel type conventions
4. Centre of mass for each vessel type and draught
5. Vessel names
6. Vessel initial positions and orientations (placed in the OrcaWave coordinate system, with global origins assumed coincident)
7. If the OrcaWave model contains Morison elements, corresponding Morison elements are attached to the appropriate vessels
8. If the OrcaWave model contains spring/dampers, corresponding links are attached to the appropriate vessels

The standard import process is then carried out automatically. All available data are imported and any decisions (e.g. which load RAOs to import) are resolved according to OrcaWave model preferences.

### Importing into an Existing Model
Data from an `.owr` file can be imported into preexisting vessel types. The process is similar to AQWA/WAMIT import, but some aspects are particular to OrcaWave: import of mesh drawing, symmetry, and vessel type length (classed as part of *structure* data) are exclusive to OrcaWave files.

#### Choice of Calculation Methods
For some data types (load RAOs, Newman QTFs, full QTFs), OrcaWave may offer results from different calculation methods. The **requested data** page lets you choose between available methods. Methods not included in the results are disabled.

**Note:** When opening an `.owr` file directly, calculation methods are chosen automatically according to OrcaWave model preferences (preferred load RAO calculation method, preferred quadratic load calculation method, preferred QTF calculation method).

#### Vessel Axes and Reference Origins
You must ensure the vessel type centre of mass is set appropriately *before* import. Almost all OrcaWave data have their reference origin at the OrcaWave body origin. OrcaFlex deduces this origin's position from the difference between centre of mass coordinates in the `.owr` file (relative to OrcaWave body origin) and the OrcaFlex vessel type centre of mass (relative to OrcaFlex vessel type origin).

In an OrcaWave analysis with non-zero heel and trim, those angles can be read directly from the `.owr` file and set as datum heel and trim for the OrcaFlex vessel type.

**Note:** This differs from WAMIT import, which requires manual entry of datum heel and trim before import, because the corresponding data cannot be read from the WAMIT `.out` file.

OrcaWave uses a horizontal reference frame for output; quantities imported into OrcaFlex (reference origins, phase origins, rotational inertia matrix, centre of buoyancy) are transformed using the datum rotations. OrcaFlex sets RAO origins, QTF origin, and added mass/damping origin to the coordinates of the OrcaWave body origin relative to the OrcaFlex vessel origin with respect to OrcaFlex vessel axes.

In OrcaWave, the phase origin is at the global origin, so RAO phase origins are the coordinates of the OrcaWave global origin relative to the OrcaFlex vessel origin.

**Warning:** The inertia matrix is defined differently between OrcaWave and OrcaFlex: in OrcaWave it is defined about the body origin with respect to horizontal body axes; in OrcaFlex it is defined about the centre of mass with respect to vessel/mesh axes. Components can differ because necessary reorientation and shift of origin are performed by import.

#### Momentum-Conservation Quadratic Loads
Significant differences from other quadratic load methods:
1. Results are referred to OrcaWave's global origin. OrcaFlex accounts for this and sets the QTF origin accordingly.
2. These loads represent total load on a multibody group as a whole. For a multibody OrcaWave analysis, OrcaFlex cannot import these collective results.
3. Full QTFs require one of the other quadratic load calculation methods. If you select full QTFs, momentum conservation cannot be selected.
4. Momentum conservation provides only horizontal components (surge, sway, yaw) of Newman QTFs. Zero values are imported for heave, roll and pitch.

#### Panel Pressure
Panel pressure results cannot be imported from an `.owr` file because there is no corresponding data item in an OrcaFlex vessel type object. However, time domain panel pressure results can be obtained for an OrcaFlex vessel if an `.owr` file is available, via a post-processing calculation after a time domain analysis.

## Cross-References
- [[Importinghydrodynamicdata.md|Importing hydrodynamic data]] -- general import process
- [[Importinghydrodynamicdata,AQWA.md|Importing AQWA data]]
- [[Importinghydrodynamicdata,WAMIT.md|Importing WAMIT data]]
- Filemenu.htm -- file menu for opening .owr files
- Generaldata.htm -- units system
- Environment,Seabeddata.htm -- water depth
- Vesseltypes,Conventions.htm -- vessel type conventions
- Vesseltypes,Structure.htm -- centre of mass
- Vesseldata.htm -- vessel names, positions, orientations
- Morisonelements.htm -- Morison elements
- Links.htm -- links (spring/dampers)
- Vesseltypes,Drawing.htm -- mesh drawing
- Vesseltypes,RAOs.htm -- RAO origins
- Vesseltypes,WavedriftandsumfrequencyQTFs.htm -- QTF origins
- Vesseltypes,Stiffness,addedmassanddamping.htm -- added mass and damping, datum rotations
- Vesselresults.htm -- vessel results (panel pressure)
