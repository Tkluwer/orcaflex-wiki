---
title: "VIVA results"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/VIVAresults.htm"
toc_path: "VIV analysis|Frequency domain models|VIVA"
source_hash: "9c963bee0b81cd8878f1ceda07eb0ac8204f4969.html"
topics: ["VIV", "VIVA", "results", "frequency-domain", "single-mode", "multi-mode", "amplitude", "fatigue", "drag-coefficient"]
entities_referenced: ["Line"]
concepts_referenced: ["VIV", "VIVA", "VIVA-results", "single-mode-response", "multi-mode-response", "max-amplitude", "max-bend-moment", "max-stress", "drag-coefficient", "fatigue-life", "natural-frequency"]
related_pages: ["VIVA.md", "VIVAdata.md", "VIVAmodesfiles.md", "Results,Summary.md", "Lineresults,Fluidloads.md"]
last_ingested: "2026-05-05"
---
# VIVA results

## Summary
This page documents how VIVA results are presented in OrcaFlex, appearing as extra worksheets in the summary results for the line. Results are organized into single mode worksheets (one per excited mode) and a multi-mode worksheet. Single mode results include max amplitude, max bend moment, max stress, drag coefficient, and fatigue life as functions of arc length. The multi-mode worksheet additionally includes a summary table of excited bending modes with natural frequencies (with and without VIV) and max amplitudes. The page notes that amplitudes in VIVA results are single amplitudes (measured from mean position to peak), and that the drag coefficients currently in use are specified by the target mode.

## Key Content

The VIVA results are presented in OrcaFlex as extra worksheets in the summary results, giving the results from the latest VIVA call. There is a separate worksheet for each excited mode, plus one for the multi-mode response. The drag coefficients currently in use are specified by the target mode.

The VIVA results are described briefly below. For more details see the VIVA documentation.

> **Note:** Amplitudes in VIVA results are single amplitudes, i.e. measured from the mean position to the peak.

### Single Mode Results
The worksheet for a given single excited mode gives a table of *single mode* results as a function of arc length along the line. The table follows the discretisation used by VIVA, so there are NP equally-spaced results points.

These are results predicted by VIVA if single-mode VIV response occurs in that mode. They include:

#### Max Amplitude
The amplitude of predicted VIV motion at that point.

#### Max Bend Moment, Max Stress
The dynamic bend moment and stress amplitudes due to VIV. Note that these do *not* include the bend moment and stress due to the mean position of the line.

#### Drag Coefficient
The predicted drag coefficient, allowing for VIV.

#### Life
The predicted fatigue life. Note that this value only accounts for the fatigue due to VIV: other sources of fatigue must be accounted for separately.

### Multi-Mode Results
The *multi-mode* worksheet contains two tables. The second of these is the multi-mode equivalent of the single mode results table; it gives the same information, but this time for the case where multi-mode VIV response occurs.

The first table summarises the bending modes that VIVA predicts as being excited. It has the following columns:

#### Mode Number
The mode number.

#### Natural Mode Frequency With and Without VIV
The natural frequencies of the mode, as calculated by VIVA. Those *without* VIV are calculated using VIVA's own default added mass coefficients (not those specified in the OrcaFlex line type data); for those *with* VIV, the VIVA default added mass coefficients have been modified to allow for VIV.

#### Max Amplitude
The largest offset of any node in this mode.

## Cross-References
- [[VIVA.md|VIVA]] -- parent topic; VIVA interface and coupling
- [[VIVAdata.md|VIVA data]] -- target mode specification
- [[VIVAmodesfiles.md|VIVA modes files]] -- generating the mode input files
- [[Results,Summary.md|Results: Summary]] -- where VIVA results worksheets appear
- [[Lineresults,Fluidloads.md|Line results: Fluid loads]] -- drag coefficient results
