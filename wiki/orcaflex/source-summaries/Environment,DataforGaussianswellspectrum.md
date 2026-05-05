---
title: "Environment: Data for Gaussian swell spectrum"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Environment,DataforGaussianswellspectrum.htm"
toc_path: "Modelling, data and results|Environment"
source_hash: "d10cd92f1c6b0f53e66e318d1629cda1d1f71fcb.html"
topics: [environment, waves, random waves, wave spectra, Gaussian swell, swell spectrum]
entities_referenced: ["Environment"]
concepts_referenced: ["Gaussian swell spectrum", "significant wave height", "spectral peak frequency", "spectral peak period", "sigma"]
related_pages: ["orcflex/source-summaries/Environment,Dataforrandomwaves.md", "orcflex/source-summaries/Environment,Wavedata.md", "orcflex/source-summaries/Wavetheory.md"]
last_ingested: "2026-05-05"
---
# Environment: Data for Gaussian swell spectrum

## Summary
This page documents the parameters required to define a Gaussian swell spectrum in OrcaFlex, which is typically used to model long period swell seas. The spectrum is specified by three parameters: significant wave height ($H_s$), one of the linked peak parameters ($f_m$ or $T_p$), and the width parameter ($\sigma$).

## Key Content

The Gaussian swell spectrum is typically used to model long period swell seas.

### H$_s$, f$_m$, T$_p$ and $\sigma$

The Gaussian swell spectrum is specified by $H_s$, one of the linked parameters $\{f_m, T_p\}$, and $\sigma$. The $f_m\text{ and }T_p$ data items are linked by the relationship $f_m=1/T_p$. If you enter one, the other will be updated accordingly.

## Cross-References
- [[Environment,Dataforrandomwaves.md|Environment: Data for random waves]] -- random wave data
- [[Wavetheory.md|Wave theory]] -- random wave theory and spectral discretisation
- [[Environment,Wavedata.md|Environment: Wave data]] -- wave type selection
- [[Waves,Wavespectra.md|Wave spectra]] -- spectral formulations (not yet ingested)
