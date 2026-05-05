---
title: "Importing hydrodynamic data"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Importinghydrodynamicdata.htm"
toc_path: "Modelling, data and results|Vessels|Importing hydrodynamic data"
source_hash: "356d4d285d2d81d298dedb5c5db265ee9996c932.html"
topics: [import, hydrodynamic data, vessel type, diffraction, RAO, QTF, added mass, damping, stiffness]
entities_referenced: [Vessel Type]
concepts_referenced: [hydrodynamic data import, reference origins, QTF data source conventions, multibody data, generic text files, symmetry, displacement RAOs, load RAOs, QTFs, added mass and damping, hydrostatic stiffness, other damping, sea state RAOs, drawing]
related_pages: ["Importinghydrodynamicdata,AQWA.md", "Importinghydrodynamicdata,Generictextfiles.md", "Importinghydrodynamicdata,Hydrostar.md", "Importinghydrodynamicdata,MOSES.md", "Importinghydrodynamicdata,OrcaWave.md", "Importinghydrodynamicdata,RAOtableheaders.md", "Importinghydrodynamicdata,WADAM.md", "Importinghydrodynamicdata,WAMIT.md"]
last_ingested: "2026-05-05"
---
# Importing hydrodynamic data

## Summary
This is the hub page for importing hydrodynamic data into OrcaFlex vessel types. It covers the general import workflow, the import vessel data form, and the distinction between importing from native formats (OrcaWave, AQWA, WAMIT) versus generic text files (with markup). It also explains how reference origins are determined, how existing data can be cleared, how multibody data is handled, and the special considerations for QTF data source conventions.

## Key Content

### General Import Process
The **import** button on the vessel types form enables the import of data from common ship response calculation packages into OrcaFlex. OrcaFlex can import directly data output by OrcaWave, AQWA and WAMIT. OrcaFlex can also import data from MOSES, Hydrostar/ARIANE and WADAM output files, as well as others, after the addition of markup text. Some packages (notably Hydrostar and WADAM) can also report their results in WAMIT format, in which case they can be imported easily and directly by OrcaFlex without the requirement for markup text.

When you press the import button, OrcaFlex prompts you to select a file. It then analyses its content to determine: what type of file it is (OrcaWave, AQWA, WAMIT, or generic), what bodies/structures it has data for, and what data it contains which OrcaFlex is capable of importing. The data types that may be imported include:

- Symmetry
- Displacement RAOs
- Load RAOs
- QTFs
- Added mass and damping
- Hydrostatic stiffness
- Structure (mass, inertia)
- Other damping
- Sea state RAOs
- Drawing

You will then see the import vessel data form, where you choose destination vessel types and draughts, check or set reference origins, and select which data types to import.

Data types disabled (greyed out) are either not present in the file or their import from that file type has not been implemented. By default, all eligible data types are selected for import. The imported data are converted to match the prevailing vessel type conventions (but see QTF data source conventions below) and scaled to match the units of the OrcaFlex model.

Following import, a messages page is created indicating success/failure and listing any errors or warnings.

### Importing Data from OrcaWave, AQWA and WAMIT
The sources & destinations page has mostly the same form for OrcaWave, AQWA and WAMIT files, with small differences. AQWA refers to *structures* and WAMIT to *bodies*; OrcaWave has bodies named by the user.

The table contains one row for each structure/body in the import file. For each source, you must select a **vessel type** and **draught** destination -- each vessel type/draught combination must be unique. Also shown are the centre of mass and the datum heel and trim angles of the vessel type/draught, as a reminder that these must be correct *before* import -- so that the relation between the OrcaFlex vessel and the OrcaWave/AQWA/WAMIT origins and axes can be determined.

**Note:** The datum heel and trim angles are not shown when importing an OrcaWave file. These data will be read from the OrcaWave file directly and, if importing stiffness, added mass and damping data, set automatically during the import process.

#### Clearing Existing Data
Checking the **clear existing data** check box removes all existing diffraction data from the relevant destination bodies before importing.

**Note:** The centre of mass and the datum heel and trim angles are never cleared, as they are necessary to determine the relationship between the OrcaFlex coordinate system and those in the imported hydrodynamic file.

#### Multibody Data
If the OrcaWave, AQWA or WAMIT file contains multibody data, you must also specify a **destination multibody group**. This multibody group does not need to exist beforehand: by default, OrcaFlex will create a new one. If you use an already-existing one, it will be emptied before the new data are imported.

When you import multibody data, the corresponding *independent* (non-multibody) data are also assigned. These independent data are hidden for a vessel type/draught in a multibody group; if you delete a vessel type/draught from a multibody group, the independent data become visible. Specifically, these data are the same stiffness and buoyancy data and the diagonal $6{\times}6$ blocks of the whole group added mass and damping matrices.

If the import file contains data for a single body only, the destination multibody group data will not be visible and no multibody data will be imported.

#### QTF Data Source Conventions
With the exception of the WAMIT RAO rotation conventions, OrcaFlex is unable to take account of the QTF data source conventions which were originally used by either AQWA or WAMIT to generate the imported QTF data, so you must set these vessel type conventions yourself. The necessary data do not appear to be output by either of these programs. The QTF data source conventions for OrcaWave are known and will be imported automatically.

### Importing Data from Generic Text Files
Generic text files refer to output from other diffraction software packages which has been marked up with specific text that enables OrcaFlex to import the data. The following data may be imported:

1. Displacement RAOs
2. Load RAOs
3. Newman QTFs
4. Frequency-dependent added mass and damping matrices

Multibody data cannot be imported from these files. Hence only a single vessel type may be selected as the destination and, though multiple draughts are allowed, *interacting* vessel data are not imported. Also, since OrcaFlex cannot determine the origin of vessel data in these files as it can for OrcaWave, AQWA and WAMIT, you must enter the reference origins and phase origins, relative to the selected vessel type origin, in OrcaFlex units and with respect to OrcaFlex vessel axes.

The values of these reference origins will be assigned to the reference origins for the imported RAO, QTF and added mass and damping data.

## Cross-References
- [[Importinghydrodynamicdata,AQWA.md|Importing AQWA data]] -- specific AQWA import details
- [[Importinghydrodynamicdata,WAMIT.md|Importing WAMIT data]] -- specific WAMIT import details
- [[Importinghydrodynamicdata,OrcaWave.md|Importing OrcaWave data]] -- specific OrcaWave import details
- [[Importinghydrodynamicdata,Generictextfiles.md|Generic text files]] -- markup format for generic imports
- Vesseltypes,Conventions.htm -- vessel type conventions
- Vesseltypes,RAOs.htm -- displacement and load RAOs
- Vesseltypes,WavedriftandsumfrequencyQTFs.htm -- wave drift and sum frequency QTFs
- Vesseltypes,Stiffness,addedmassanddamping.htm -- stiffness, added mass and damping
- Vesseltypes,Structure.htm -- vessel type structure including centre of mass and mass
- Vesseltypes,Otherdamping.htm -- other damping
- Vesseltypes,SeastatedisturbanceRAOs.htm -- sea state disturbance RAOs
- Vesseltypes,Drawing.htm -- vessel drawing
- Vesseltypes,Multibodydata.htm -- multibody data
- Generaldata.htm -- units of the OrcaFlex model
