---
title: "Importing hydrodynamic data: WADAM"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Importinghydrodynamicdata,WADAM.htm"
toc_path: "Modelling, data and results|Vessels|Importing hydrodynamic data"
source_hash: "b13a92a37dbabeff87a47a562f82b34659f0ec20.html"
topics: [import, hydrodynamic data, WADAM, WAMIT format, RAO, QTF, added mass, damping, non-dimensional, scaling factors]
entities_referenced: [Vessel Type]
concepts_referenced: [WADAM import, WAMIT-format output, transposition of RAO/QTF tables, full QTFs incompleteness, non-dimensional added mass and damping, re-dimensionalising factors, scaling factor markup]
related_pages: ["Importinghydrodynamicdata.md", "Importinghydrodynamicdata,Generictextfiles.md", "Importinghydrodynamicdata,WAMIT.md"]
last_ingested: "2026-05-05"
---
# Importing hydrodynamic data: WADAM

## Summary
This page covers importing hydrodynamic data from WADAM into OrcaFlex. The recommended approach is to save results in WAMIT format (available in WADAM v9.2+), which can then be imported natively. If WAMIT format is unavailable, data requires manipulation: RAO and QTF tables must be transposed (they are row-oriented instead of column-oriented), and full $6{\times}6$ added mass/damping matrices require complex non-dimensional scaling with separate factors for each sub-matrix. An extended example demonstrates the re-dimensionalising process.

## Key Content

### Preferred Method: WAMIT Format
The easiest way to import from WADAM is to save results in WAMIT format (available in WADAM v9.2+). Complete WAMIT-format files are not saved by default; a specific procedure is required (described in the WADAM manual). Once you have a WAMIT-format `.out` file, OrcaFlex recognises it and imports it as native WAMIT files, with no markup needed.

### RAOs
OrcaFlex is not able to import any WADAM RAO data directly: WADAM displacement and load RAO tables have the 6 degrees of freedom arranged as rows rather than columns, and it is not possible to mark up this format consistently with the required OrcaFlex headers. The suggested workaround is to read the file into Excel (or similar), transpose each RAO table, add the required markup text, and save as text for import.

### QTFs
Newman QTFs, as for RAOs, are transposed by WADAM from the required format. Again, transpose each table in Excel and add the required markup text.

Full QTFs cannot be imported in a straightforward way from WADAM. They are written to the WAMIT-format `.out` file, but WADAM uses an early version of WAMIT so it does not output a complete set of full QTFs. The generic text format does not support full QTFs.

### Added Mass and Damping
WADAM's native output includes $6{\times}6$ added mass and damping matrices in a non-dimensional form which can be imported with the required markup, so long as the non-dimensionalising factors are specified.

Since the data are fully non-dimensional, the scaling is complex: factors differ between added mass and damping matrices, and each matrix requires a different factor for each constituent $3{\times}3$ sub-matrix (since their units differ). Full details of the calculation are given in the WADAM output file itself (search for 'non-dimensional').

The non-dimensional definitions from WADAM:

| | I=1-3, J=1-3 | I=1-3, J=4-6 | I=4-6, J=1-3 | I=4-6, J=4-6 |
|---|---|---|---|---|
| Mass inertia matrix | RO*VOL | RO*VOL*L | RO*VOL*L | RO*VOL*L*L |
| Added mass matrix | RO*VOL | RO*VOL*L | RO*VOL*L | RO*VOL*L*L |
| Damping matrix | RO*VOL*SQRT(G/L) | RO*VOL*SQRT(G*L) | RO*VOL*SQRT(G*L) | RO*VOL*L*SQRT(G*L) |
| Restoring matrices | RO*VOL*G/L | RO*VOL*G | RO*VOL*G | RO*VOL*G*L |

Where RO=density, G=gravity, L=characteristic length, VOL=displaced volume.

From these, the user computes scaling factors and enters them using the markup:

```
***OrcaFlex Added Mass Scaling Factor Start***
TopLeft=8043175
TopRight=80431750
BottomRight=804317500
***OrcaFlex Added Mass Scaling Factor End***

***OrcaFlex Damping Scaling Factor Start***
TopLeft=7966398
TopRight=79663980
BottomRight=796639800
***OrcaFlex Damping Scaling Factor End***
```

**Warning:** Remember that you must ensure the units of your re-dimensioned WADAM added mass and damping data are consistent with your OrcaFlex model units. If your OrcaFlex and WADAM units differ, modify the scaling factors accordingly.

## Cross-References
- [[Importinghydrodynamicdata.md|Importing hydrodynamic data]] -- general import process
- [[Importinghydrodynamicdata,Generictextfiles.md|Generic text files]] -- markup format, including scaling factors and added mass/damping markup
- [[Importinghydrodynamicdata,WAMIT.md|Importing WAMIT data]] -- WAMIT format import and full QTF incompleteness for pre-v6 WAMIT
