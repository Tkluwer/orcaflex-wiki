---
title: "Importing hydrodynamic data: AQWA"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Importinghydrodynamicdata,AQWA.htm"
toc_path: "Modelling, data and results|Vessels|Importing hydrodynamic data"
source_hash: "9126e001bcc8b9f41c37ad9bf9b391db2757ef65.html"
topics: [import, hydrodynamic data, AQWA, vessel type, diffraction, RAO, QTF, added mass, damping, stiffness, multibody]
entities_referenced: [Vessel Type]
concepts_referenced: [AQWA import, reference frames, units detection, RAO import, QTF import, added mass and damping, hydrostatic stiffness, other damping, mass and inertia import, sea state RAOs, multibody data]
related_pages: ["Importinghydrodynamicdata.md", "Importinghydrodynamicdata,WAMIT.md", "Importinghydrodynamicdata,OrcaWave.md"]
last_ingested: "2026-05-05"
---
# Importing hydrodynamic data: AQWA

## Summary
This page details the specific procedures and considerations for importing hydrodynamic data from AQWA output files (`.lis` files) into OrcaFlex. It covers units detection, reference frame transformations, and the import of each data type including RAOs, QTFs, stiffness/added mass/damping, other damping, mass/inertia, sea state RAOs, and multibody data. A critical warning notes that the import code was developed without assistance from AQWA's developers.

## Key Content

### General Notes
AQWA results are output in dimensional form, to a text file with a `.lis` extension.

**Warning:** The OrcaFlex import of AQWA output data has been developed without assistance from the developers of AQWA. As a result there may be deficiencies in the OrcaFlex import code and you must carefully review the imported hydrodynamic data to confirm the correctness of the import procedure.

One known issue is that the AQWA output file contains no reliable indication of any yaw rotation between the AQWA fixed reference axes and the analysed structures. In the absence of this information OrcaFlex interprets motions imported along and about the AQWA output x-direction as surge and roll, motions imported along and about the AQWA output y-direction as sway and pitch, etc. This may be significant for users making use of the AQWA "move structure" data record.

### Units
OrcaFlex first attempts to determine the units in use in the file from the values it contains for acceleration due to gravity and water density and the knowledge that the unit of time is the second. If successful, OrcaFlex will scale the data from the file units to the OrcaFlex model units. If the units cannot be determined, or if they are a mixture of SI and US, OrcaFlex will be unable to convert the data: raw data will be imported unscaled and a warning issued.

### Reference Frames
You must ensure that the vessel type centre of mass coordinates are set appropriately in OrcaFlex *before* importing AQWA data.

Almost all of the AQWA data have their reference origin at the vessel centre of mass, so OrcaFlex sets the RAO origins, QTF origin, and reference origin for stiffness, added mass and damping to the value of the centre of mass given on the vessel types structure page. RAO phase origins, likewise, are at the vessel centre of mass.

It is also possible to define a hull model in AQWA which represents that vessel at non-zero heel and trim. In this case, those angles should be entered as the datum rotations for the OrcaFlex vessel type **before** importing.

The only vessel reference point imported from AQWA which is not placed at the centre of mass is the centre of buoyancy. OrcaFlex deduces the position of the AQWA global origin relative to the OrcaFlex vessel origin from the difference between the centres of mass in the two systems, following which the position of the centre of buoyancy can be expressed relative to the OrcaFlex vessel origin. Finally, the imported position is rotated through the vessel type datum heel and trim angles.

### RAOs
Displacement RAOs are imported in a straightforward way. Load RAOs are imported including the Froude-Krylov contribution. Since AQWA and OrcaFlex use the same conventions for vessel headings, RAO directions are imported directly and require no adjustment.

### QTFs
QTFs are imported and, as with RAOs, no adjustment is necessary for directions. AQWA writes **full QTFs** to a separate text file with the same name as the `.lis` file but a `.qtf` extension: if this `.qtf` file is present in the same folder as the `.lis` file, OrcaFlex will automatically import the QTF data it contains. **Newman QTFs** are imported directly from the `.lis` file.

### Stiffness, Added Mass and Damping
AQWA outputs the whole $6{\times}6$ matrices for added mass and damping but, on theoretical grounds (at least for zero forward speed), this matrix should be symmetric. OrcaFlex enforces this symmetry, so imports only the upper right triangle of each matrix and sets the lower left triangle values to match. You will receive a warning if any of these matrices are significantly non-symmetric.

The $Z$-component of the reference origin datum position is imported. AQWA does not output the heel and trim values at the reference origin datum position, so these values may be required as input to OrcaFlex *before* the AQWA data are imported. The datum rotations are therefore left unchanged by import of AQWA data.

The value of displaced volume is taken from the figure given by AQWA for "mesh-based displacement". Centre of buoyancy is read in if given in the AQWA file (it isn't always).

The heave, roll and pitch components of the hydrostatic stiffness matrix are imported. Again, only the upper right triangle is used, and a warning is issued if the AQWA data are non-symmetric.

**Note:** AQWA may output the stiffness matrix twice, under the hydrostatic and hydrodynamic headings. If so, and if the two matrices are not the same, a warning will be given and the 'hydrostatic' form will be imported.

### Other Damping
Later versions of AQWA output "additional damping (frequency independent)" as a $6{\times}6$ matrix. OrcaFlex interprets this as other damping having a linear damping effect on the wave frequency motion of the vessel. Upon import, the other damping frame of reference is set to matching calculation mode and other damping calculated from primary is set to wave frequency motion.

Only the diagonal values of the matrix are imported, since those are the only values OrcaFlex allows for. In general these data are likely to be zero, with the possible exception of the roll-roll term.

### Mass and Inertia
Mass and moments of inertia are imported if requested. Since they are referred to the centre of mass in both AQWA and OrcaFlex, no reference-origin transformation is necessary. The full inertia tensor will be rotated from the diffraction frame to vessel axes if the datum rotations are non-zero.

### Sea State RAOs
We have no information on the form of AQWA sea state RAOs, so they cannot be imported from AQWA files.

### Multibody Data
If the file contains data for more than one structure, OrcaFlex will treat all the structures as being members of a multibody group and import the multibody data accordingly.

## Cross-References
- [[Importinghydrodynamicdata.md|Importing hydrodynamic data]] -- general import process
- Generaldata.htm -- units of the OrcaFlex model
- Vesseltypes,RAOs.htm -- RAO origins and directions
- Vesseltypes,WavedriftandsumfrequencyQTFs.htm -- QTF origin
- Vesseltypes,Stiffness,addedmassanddamping.htm -- added mass, damping, hydrostatic stiffness, centre of buoyancy, displaced volume, datum positions
- Vesseltypes,Structure.htm -- centre of mass, mass, moments of inertia
- Vesseltypes,Otherdamping.htm -- other damping
- Vesseltypes,Multibodydata.htm -- multibody groups
- Vesseltheory,Framesofreference.htm -- diffraction and vessel frames
