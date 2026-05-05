---
title: "Time domain filtering"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Timedomainfiltering.htm"
toc_path: "Modelling, data and results"
source_hash: "4020bb19e98d0ea59bbefa58ffe1ce69218cd2e6.html"
topics: ["dynamics", "filtering", "time-domain", "Butterworth", "signal-processing", "VIV", "diffraction"]
entities_referenced: []
concepts_referenced: ["time-domain-filtering", "Butterworth-filter", "low-pass-filter", "signal-separation", "wave-frequency", "low-frequency", "phase-lag"]
related_pages: ["Timedomainmodels.md", "Useofdiffractionanalysisdata.md", "Vesseldata,Calculationdata.md"]
last_ingested: "2026-05-05"
---
# Time domain filtering

## Summary
This page describes the time domain filtering used internally by OrcaFlex to separate signals into low frequency and high frequency parts during a simulation. A second order Butterworth digital filter is employed, with the filter characterised by amplitude fall-off and phase lag plots. The filter is used in VIV modelling and in the handling of diffraction analysis data.

## Key Content

### Purpose
OrcaFlex sometimes requires dynamic behaviour to be filtered while the simulation is in progress. The filtering is intended to **separate signals into low frequency and high frequency parts**, based on some chosen dividing period.

### Filter type
A **second order Butterworth digital filter** is used, as described in Bellanger, 1989.

### Filter characteristics
Time domain digital filters are not perfect: they do not offer a pure step function precisely at the dividing period. Rather, there is a **fall-off of amplitude** from well above the dividing period and the amplitude approaches zero some way below the dividing period. Additionally, there is a **phase shift** of the filtered signal which should be considered.

The page includes example RAO amplitude and phase lag plots characterising the filter performance.

## Cross-References
- [[Timedomainmodels.md|Time domain models]] -- VIV model filtering (filter period)
- [[Useofdiffractionanalysisdata.md|Use of diffraction analysis data]] -- filtering for diffraction loads
- [[Vesseldata,Calculationdata.md|Vessel data: Calculation data]] -- primary motion filtering
