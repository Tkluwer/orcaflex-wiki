---
title: "Results: Spectral density graphs"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Results,Spectraldensitygraphs.htm"
toc_path: "User interface|Results"
source_hash: "419fba0f3bb0e365e232b92917a50a15233a5921.html"
topics: [results, spectral-density, PSD, power-spectral-density, Fourier-transform, frequency-domain, time-domain, graph]
entities_referenced: []
concepts_referenced: ["power-spectral-density", "one-sided-PSD", "Fourier-transform", "fundamental-frequency", "spectral-density"]
related_pages: ["Results,Producingresults.md", "Results,Selectingresults.md", "Results,Statistics.md", "Results,Spectralresponsegraphs.md", "Dynamicanalysis,Frequencydomainsolution.md", "Generaldata,Results.md", "Wavetheory.md", "Dynamicanalysis.htm"]
last_ingested: "2026-05-05"
---
# Results: Spectral density graphs

## Summary
Spectral density graphs plot the one-sided power spectral density (PSD) for a selected result. For time domain simulations the PSD is calculated by extracting the time history and then deriving the PSD using the Fourier transform (fundamental frequency is set on the general data form). For frequency domain simulations with random wave analysis, the result spectral density is available directly. Multiple variables can be selected for a single graph.

## Key Content

### Overview
These graphs plot the one-sided power spectral density (PSD) for the selected result.

For [time domain](Dynamicanalysis.htm#TimeDomainDynamicAnalysis) simulations the PSD is calculated by first extracting the time history for the result, and then deriving the PSD using the Fourier transform. The fundamental frequency is specified on the [general data form](Generaldata,Results.htm#SpectralDensityFundamentalFrequency).

For [frequency domain](Dynamicanalysis.htm#FrequencyDomainDynamicAnalysis) simulations the [result spectral density](Dynamicanalysis,Frequencydomainsolution.htm#Statistics) is available if a [random](Wavetheory.htm) wave analysis has been run.

### To obtain a spectral density graph:
1. Select the **spectral density graph** [result type](Results,Producingresults.htm#ResultType).
2. Select the [object](Results,Producingresults.htm#ResultsObject).
3. For time domain simulations, select the [period](Results,Producingresults.htm#ResultsPeriod).
4. For a [frequency domain](Dynamicanalysis.htm#FrequencyDomainDynamicAnalysis) simulation at [low frequency, combined linearisation](Generaldata,Frequencydomain.htm#FrequencyDomainSolutionFrequencies) solution frequencies, select the [frequency domain solve type](Results,Producingresults.htm#ResultsFrequencyDomainSolveType).
5. Select the [variable](Results,Selectingresults.htm). More than one variable can be selected.
6. Click the **show** button.

## Cross-References
- [[Results,Producingresults.md|Results: Producing results]] -- result type, object, period, frequency domain solve type
- [[Results,Selectingresults.md|Results: Selecting results]] -- variable selection
- [[Results,Statistics.md|Results: Statistics]] -- frequency domain statistics
- [[Results,Spectralresponsegraphs.md|Results: Spectral response graphs]] -- companion spectral graph type
- [[Dynamicanalysis,Frequencydomainsolution.md|Frequency domain solution]] -- result spectral density
- [[Generaldata,Results.md|General data: Results]] -- spectral density fundamental frequency
- [[Wavetheory.md|Wave theory]] -- random wave analysis requirement
