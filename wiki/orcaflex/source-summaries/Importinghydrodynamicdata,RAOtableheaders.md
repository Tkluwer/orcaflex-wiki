---
title: "Importing hydrodynamic data: RAO table headers"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Importinghydrodynamicdata,RAOtableheaders.htm"
toc_path: "Modelling, data and results|Vessels|Importing hydrodynamic data"
source_hash: "82ea010bc1f25e9732e1912285f8638531f87f47.html"
topics: [import, hydrodynamic data, RAO, table headers, text file format]
entities_referenced: [Vessel Type]
concepts_referenced: [RAO table headers, generic text file import, period/frequency specification, RAO amplitude and phase headers]
related_pages: ["Importinghydrodynamicdata,Generictextfiles.md"]
last_ingested: "2026-05-05"
---
# Importing hydrodynamic data: RAO table headers

## Summary
This is a compact reference page listing the valid header strings used when importing RAOs from generic text files. It defines headers for wave period/frequency and for the amplitude and phase of all six degrees of freedom in OrcaFlex vessel axes.

## Key Content

When importing RAOs from a text file, the following strings can be used in the header line:

| Header string | Column contains |
|---|---|
| WP | Wave period in seconds |
| WFH | Wave frequency in hertz |
| WFR | Angular wave frequency in radians/second |
| XA | Surge amplitude |
| XP | Surge phase |
| YA | Sway amplitude |
| YP | Sway phase |
| ZA | Heave amplitude |
| ZP | Heave phase |
| RXA | Roll amplitude |
| RXP | Roll phase |
| RYA | Pitch amplitude |
| RYP | Pitch phase |
| RZA | Yaw amplitude |
| RZP | Yaw phase |

In these header strings *X*, *Y* and *Z* represent the vessel axes, *A* denotes amplitude, *P* denotes phase and *R* rotation about the given axis.

## Cross-References
- [[Importinghydrodynamicdata,Generictextfiles.md|Generic text files]] -- how to use these headers in RAO import markup
