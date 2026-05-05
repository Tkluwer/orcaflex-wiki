---
title: "Environment: Data for response calculation"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Environment,Dataforresponsecalculation.htm"
toc_path: "Modelling, data and results|Environment"
source_hash: "ee9b86fe3b0b7a98c6afb37d9a0478b9507c340d.html"
topics: [environment, waves, response calculation, spectral response analysis, white noise spectrum, significant wave height, FFT frequencies, wave components]
entities_referenced: ["Environment"]
concepts_referenced: ["response calculation", "spectral response analysis", "truncated white noise spectrum", "significant wave height", "spectral moment", "zero crossing period", "target frequency range", "FFT frequencies", "Nyquist frequency", "fundamental frequency"]
related_pages: ["orcflex/source-summaries/Environment,Dataforrandomwaves.md", "orcflex/source-summaries/Wavetheory.md"]
last_ingested: "2026-05-05"
---
# Environment: Data for response calculation

## Summary
The response calculation wave type is a special wave type used exclusively for spectral response analysis in OrcaFlex. It models a truncated white noise spectrum -- energy spread evenly over a user-defined frequency range. Key parameters are the significant wave height ($H_s$), which determines the total spectral energy, and the target frequency range. Wave components are carefully chosen to match the FFT frequencies used in spectral response calculation, and OrcaFlex reports the resulting number of components and any coverage issues.

## Key Content

The **response calculation** wave type is only used for spectral response analysis, and has the following data.

### H$_s$

The significant wave height of the truncated white noise spectrum used for the spectral response analysis. A truncated white noise spectrum has energy spread evenly over a specified range of frequencies.

The total energy of the spectrum is determined by $H_s$ using the standard formula $m_0 = (H_s/4)^2$, where $m_0$ is the zeroth spectral moment, i.e. the total spectral energy. OrcaFlex reports the value of $T_z = (m_0/m_2)^{1/2}$. This value is not editable: it depends entirely on $H_s$.

A discussion of the issues involved in choosing $H_s$ is given in load cases data for spectral analysis.

### Target frequency range

The frequency range of the truncated white noise spectrum used for the spectral response analysis.

The wave components that OrcaFlex uses to represent this spectrum are carefully chosen. They are selected to match the frequencies produced by the fast Fourier transform (FFT) used to calculate the spectral response. This process is described in more detail in the spectral response analysis theory section.

It is possible for the range of FFT frequencies to fail to cover the target frequency range. OrcaFlex reports the fundamental (minimum) and Nyquist (maximum) FFT frequencies on the data form, so you can see if this is the case; you will also be warned at the start of the simulation. If this happens then the simulation will still proceed, using as much of the target range as possible.

The resulting number of wave components is also reported; again, it is possible that this number is insufficient to represent the spectral response accurately, and if this is the case OrcaFlex will report an error at the start of the simulation. The number of components is governed by the length of the response calculation simulation period and the sample interval.

## Cross-References
- [[Spectralresponseanalysis.md|Spectral response analysis]] (not yet ingested)
- [[Environment,Dataforrandomwaves.md|Environment: Data for random waves]] -- spectral moments
- [[Fatigueanalysis,Loadcasesdataforspectralanalysis.md|Load cases data for spectral analysis]] (not yet ingested)
- [[Generaldata,Responsecalculation.md|Response calculation data]] (not yet ingested)
- [[Generaldata,Logging.md|Logging data]] (not yet ingested)
