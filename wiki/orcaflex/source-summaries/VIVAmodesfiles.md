---
title: "VIVA modes files"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/VIVAmodesfiles.htm"
toc_path: "VIV analysis|Frequency domain models|VIVA"
source_hash: "a1e6acf63210c8196d36201fdd9ec425fcbc6ad6.html"
topics: ["VIV", "VIVA", "modes-files", "frequency-domain", "modal-analysis", "mode-selection", "discretisation"]
entities_referenced: ["Line"]
concepts_referenced: ["VIV", "VIVA", "modes-files", "modal-analysis", "mode-selection", "equally-spaced-discretisation", "interpolation"]
related_pages: ["VIVA.md", "VIVAdata.md", "SHEAR7modesfile.md", "Modalanalysis,Dataandresults.md"]
last_ingested: "2026-05-05"
---
# VIVA modes files

## Summary
This page briefly describes how VIVA modes files are generated from OrcaFlex. The VIVA input files specify that transverse mode frequencies, shapes and curvatures are supplied in files `freq.in`, `modes_us.in` and `curv_us.in`, created by an OrcaFlex modal analysis. The procedure for selecting transverse modes is identical to that used for SHEAR7. Because VIVA requires an equally-spaced discretisation of the line, the mode shapes and curvatures files may be interpolated from the original OrcaFlex modes. Both the OrcaFlex model discretisation and the equally spaced VIVA discretisation must be sufficiently fine to capture the modes important to the analysis.

## Key Content

The VIVA input files that are exported from OrcaFlex specify that transverse mode frequencies, shapes and curvatures are supplied in files `freq.in`, `modes_us.in` and `curv_us.in`. These files are created by an OrcaFlex modal analysis. The procedure for selecting transverse modes is identical to that used for SHEAR7.

Because VIVA requires an equally-spaced discretisation of the line, the mode shapes and curvatures files may be interpolated from the original OrcaFlex modes which reflect the OrcaFlex model discretisation. This discretisation of the data supplied to VIVA is determined by the number of points specified on the VIVA data form. For the calculation to be accurate both the OrcaFlex model discretisation and the equally spaced discretisation used by VIVA must be sufficiently fine to capture the modes that are important to the VIVA analysis.

## Cross-References
- [[VIVA.md|VIVA]] -- parent topic; VIVA interface and coupling methods
- [[VIVAdata.md|VIVA data]] -- number of points (NP) for VIVA discretisation
- [[SHEAR7modesfile.md|SHEAR7 modes file]] -- identical mode selection procedure
- [[Modalanalysis,Dataandresults.md|Modal analysis: Data and results]] -- performing modal analysis for VIV
