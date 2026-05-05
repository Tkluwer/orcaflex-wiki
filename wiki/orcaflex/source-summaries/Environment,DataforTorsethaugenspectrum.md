---
title: "Environment: Data for Torsethaugen spectrum"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Environment,DataforTorsethaugenspectrum.htm"
toc_path: "Modelling, data and results|Environment"
source_hash: "294683a1688d8a9e18df0c432ce5e5746273bec4.html"
topics: [environment, waves, random waves, wave spectra, Torsethaugen, double-peaked spectra, North Sea, swell, wind-dominated, swell-dominated]
entities_referenced: ["Environment"]
concepts_referenced: ["Torsethaugen spectrum", "double peaked spectra", "North Sea conditions", "wind-dominated sea", "swell-dominated sea", "significant wave height", "spectral peak frequency", "spectral peak period", "primary spectral peak", "secondary spectral peak", "wave trains"]
related_pages: ["orcflex/source-summaries/Environment,Dataforrandomwaves.md", "orcflex/source-summaries/Wavetheory.md", "orcflex/source-summaries/Environment,Wavedata.md"]
last_ingested: "2026-05-05"
---
# Environment: Data for Torsethaugen spectrum

## Summary
The Torsethaugen spectrum is a double-peaked spectrum particularly suited to North Sea conditions, representing sea states with both remotely generated swell and local wind-generated waves. It is defined by $H_s$ and one of the linked parameters $\{f_m, T_p\}$. The resulting spectral peaks $f_{m1}$ and $f_{m2}$ distinguish between wind-dominated and swell-dominated sea states. A warning advises that separate OrcaFlex wave trains are more appropriate for bi-directional conditions.

## Key Content

The Torsethaugen spectrum is a double peaked spectrum particularly suited to North Sea conditions. It enables you to represent sea states that include both a remotely generated swell and local wind-generated waves.

Full details of the formulation used are found in the Torsethaugen and Haver paper.

### H$_s$, f$_m$ and T$_p$

The Torsethaugen spectrum is defined by $H_s$ and one of the linked parameters $\{f_m, T_p\}$. The $f_m\text{ and }T_p$ data items are linked by the relationship $f_m=1/T_p$. If you enter one, the other will be updated accordingly.

### f$_{m1}$ and f$_{m2}$

The frequencies for the primary and secondary spectral peaks. For both wind-dominated and swell-dominated sea states, $f_{m1}{=}f_m$. For wind-dominated sea states, $f_{m1}{\gt}f_{m2}$. For swell-dominated seas, $f_{m1}{\lt}f_{m2}$.

| | |
|---|---|
| **Warning:** | The Torsethaugen spectrum makes no allowance for the directionality of the swell and wind components of the sea state but, in reality, the separate components frequently come from different directions. It is therefore more appropriate to model a bi-directional two-peaked sea state using two separate OrcaFlex wave trains, one for the swell component and one for the local wind generated component. |

## Cross-References
- [[Environment,Dataforrandomwaves.md|Environment: Data for random waves]] -- common random wave data
- [[Environment,Wavedata.md|Environment: Wave data]] -- wave trains
- [[Referencesandlinks.md|References and links]] -- Torsethaugen and Haver, 2004 (not yet ingested)
