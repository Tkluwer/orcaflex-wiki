---
title: "Results: Spectral response graphs"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Results,Spectralresponsegraphs.htm"
toc_path: "User interface|Results"
source_hash: "05b769a740209c37d97697bab7f036138ebdf508.html"
topics: [results, spectral-response, RAO, transfer-function, amplitude, wave-frequency, graph]
entities_referenced: []
concepts_referenced: ["RAO", "transfer-function", "wave-frequency", "response-calculation-wave", "random-wave", "wave-spectrum"]
related_pages: ["Results,Producingresults.md", "Results,Selectingresults.md", "Results,Spectraldensitygraphs.md", "Dynamicanalysis,Frequencydomainsolution.md", "Environment,Wavedata.md", "Wavetheory.md", "Waves,Wavespectra.md", "Generaldata,Frequencydomain.md"]
last_ingested: "2026-05-05"
---
# Results: Spectral response graphs

## Summary
Spectral response graphs show the amplitude of the total transfer function (|RAO|) that maps the wave elevation process to a selected result process. In the time domain, these graphs require a response calculation wave. In the frequency domain, they require a random wave simulation at wave frequency or low frequency combined linearisation solution frequencies, with a single wave spectrum without spreading. The graph is only available once the simulation is completed, and plots RAO amplitude on the Y axis against wave frequency on the X axis.

## Key Content

### Overview
Spectral response graphs show the *amplitude* of the total transfer function, or [|RAO|](Dynamicanalysis,Frequencydomainsolution.htm#Statistics), that maps the wave elevation process to the result process.

In the [time domain](Dynamicanalysis.htm#TimeDomainDynamicAnalysis) these graphs are available only if you have run a [response calculation wave](Environment,Wavedata.htm#SeaWaveType).

In the [frequency domain](Dynamicanalysis.htm#FrequencyDomainDynamicAnalysis) these graphs are available only if you have run a [random wave](Wavetheory.htm) frequency domain simulation, at *wave frequency*, or *low frequency, combined linearisation*, [solution frequencies](Generaldata,Frequencydomain.htm#FrequencyDomainSolutionFrequencies), and the wave train is defined by a *single* wave [spectrum](Waves,Wavespectra.htm) without spreading.

The graph is only available once the simulation has been completed.

The graph plots the calculated RAO amplitude for the selected variable on the Y axis and wave frequency on the X axis.

### To obtain a spectral response graph:
1. Select the **spectral response graph** [result type](Results,Producingresults.htm#ResultType).
2. Select the [object](Results,Producingresults.htm#ResultsObject).
3. For a [frequency domain](Dynamicanalysis.htm#FrequencyDomainDynamicAnalysis) simulation at [low frequency, combined linearisation](Generaldata,Frequencydomain.htm#FrequencyDomainSolutionFrequencies) solution frequencies, select **wave frequency** for the [frequency domain solve type](Results,Producingresults.htm#ResultsFrequencyDomainSolveType).
4. Select the [variable](Results,Selectingresults.htm). More than one variable can be selected.
5. Click the **show** button.

## Cross-References
- [[Results,Producingresults.md|Results: Producing results]] -- result type, object, frequency domain solve type
- [[Results,Selectingresults.md|Results: Selecting results]] -- variable selection
- [[Results,Spectraldensitygraphs.md|Results: Spectral density graphs]] -- companion spectral graph type
- [[Dynamicanalysis,Frequencydomainsolution.md|Frequency domain solution]] -- RAO and transfer function details
- [[Environment,Wavedata.md|Environment: Wave data]] -- response calculation wave type
- [[Wavetheory.md|Wave theory]] -- random wave analysis requirement
- [[Waves,Wavespectra.md|Waves: Wave spectra]] -- single spectrum without spreading requirement
- [[Generaldata,Frequencydomain.md|General data: Frequency domain]] -- solution frequencies
