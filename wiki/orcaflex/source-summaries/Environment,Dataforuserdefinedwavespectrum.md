---
title: "Environment: Data for user defined wave spectrum"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Environment,Dataforuserdefinedwavespectrum.htm"
toc_path: "Modelling, data and results|Environment"
source_hash: "b32ace08b532a3e07ea5701e0b0febbcaee97aba.html"
topics: [environment, waves, random waves, user-defined spectrum, wave spectra, spectral energy, linear interpolation, spectral moments]
entities_referenced: ["Environment"]
concepts_referenced: ["user defined wave spectrum", "spectral energy", "linear interpolation", "significant wave height", "zero crossing period", "spectral moments"]
related_pages: ["orcflex/source-summaries/Environment,Dataforrandomwaves.md", "orcflex/source-summaries/Wavetheory.md"]
last_ingested: "2026-05-05"
---
# Environment: Data for user defined wave spectrum

## Summary
This page documents how to define a custom wave spectrum in OrcaFlex using a table of (frequency, spectral energy) pairs. Frequencies need not be equally spaced; OrcaFlex uses linear interpolation for intermediate values and takes $S(f)$ as zero outside the table range. The resulting significant wave height $H_s$ and zero crossing period $T_z$ are calculated from the spectral moments and reported on the data form.

## Key Content

A user-defined wave spectrum is given by a table of pairs of values of **frequency** $f$ and **S**, the spectral energy $S(f)$.

The given values of $f$ do not need to be equally-spaced. For intermediate values of $f$, OrcaFlex will obtain $S(f)$ by linear interpolation. S(f) is taken as zero for values of $f$ outside the range of the table. Your table should therefore include enough points to adequately define the shape of $S(f)$ (particularly where $S(f)$ has a wide range or high curvature) and should cover the full frequency range over which the spectrum has significant energy.

OrcaFlex reports on the data form the values $H_s\text{ and }T_z$ for the given spectrum. These are calculated using the standard formulae
\begin{align}
    H_s &= 4 m_0^{1/2} \\
    T_z &= (m_0/m_2)^{1/2}
\end{align}
where $m_0$ and $m_2$ are the zeroth and second spectral moments.

## Cross-References
- [[Environment,Dataforrandomwaves.md|Environment: Data for random waves]] -- spectral moments, common random wave data
- [[Environment,Wavedata.md|Environment: Wave data]] -- wave type selection
