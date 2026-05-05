---
title: "Importing hydrodynamic data: MOSES"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Importinghydrodynamicdata,MOSES.htm"
toc_path: "Modelling, data and results|Vessels|Importing hydrodynamic data"
source_hash: "6d980bbd295188a8981276df17897f6a8175ae90.html"
topics: [import, hydrodynamic data, MOSES, RAO, QTF, added mass, damping, markup, .ppo file]
entities_referenced: [Vessel Type]
concepts_referenced: [MOSES import, encounter frequency, RAO markup, QTF markup, added mass and damping import, scaling factors, diagonal added mass, radii of gyration]
related_pages: ["Importinghydrodynamicdata.md", "Importinghydrodynamicdata,Generictextfiles.md"]
last_ingested: "2026-05-05"
---
# Importing hydrodynamic data: MOSES

## Summary
This page covers importing hydrodynamic data from MOSES into OrcaFlex, with caveats about encounter frequency and added mass/damping formats. It provides complete examples of markup for displacement RAOs, load RAOs, Newman QTFs, and added mass/damping matrices from MOSES `.ppo` files, including conventions and units specification. Two methods of importing added mass/damping are discussed: full $6{\times}6$ matrices from `.ppo` files (with mass scaling), and diagonal elements only (not directly supported).

## Key Content

### Caveats
- MOSES reports *encounter* period or frequency, to account for vessel speed. OrcaFlex requires data at actual wave period/frequency, so your MOSES model vessel should not have any forward speed.
- To import added mass and damping data, select the MOSES option to output full $6{\times}6$ matrices; import from the `.ppo` file this creates.

### RAOs
Examples shown for MOSES displacement RAOs and wave load RAOs. RAO and phase origins are not imported from text files -- take particular care with MOSES output to set these correctly since the RAO origin and phase origin may differ.

Conventions for the example MOSES data:
```
RAOResponseUnits = degrees
RAOWaveUnit = amplitude
RAOPhaseConvention = leads
RAOPhaseUnitsConvention = degrees
RAOPhaseRelativeToConvention = crest
SurgePositive = aft
SwayPositive = starboard
HeavePositive = up
RollPositiveStarboard = up
PitchPositiveBow = up
YawPositiveBow = port
```

### Newman QTFs
Newman QTFs in all six degrees of freedom are included in the MOSES output example.

### Added Mass and Damping
Two forms of output:

**(i) Full matrices:** MOSES optionally outputs full $6{\times}6$ matrices to a `.ppo` file -- the only format supported by OrcaFlex import. MOSES presents these matrices scaled by mass. Since OrcaFlex requires non-normalized data, the import process must account for this scaling. A scaling factor block specifies the vessel mass:

```
***OrcaFlex Scaling Factor Start***
1381.8
***OrcaFlex Scaling Factor End***
```

**Warning:** You must ensure that your OrcaFlex model units are the same as the units of your MOSES added mass and damping data, including the unit of mass for the scaling factor, before importing.

**(ii) Diagonal elements only:** The standard MOSES output file may contain tables of the diagonal elements of the added mass and damping matrices. OrcaFlex cannot import these directly since the rotational components are presented as radii of gyration. To import, first convert rotational values from radii of gyration to added inertia and rotational damping according to the MOSES formulation.

## Cross-References
- [[Importinghydrodynamicdata.md|Importing hydrodynamic data]] -- general import process and reference/phase origins
- [[Importinghydrodynamicdata,Generictextfiles.md|Generic text files]] -- markup format for generic imports
