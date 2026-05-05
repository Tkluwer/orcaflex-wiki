---
title: "Environment: Data for Ochi-Hubble spectrum"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Environment,DataforOchi-Hubblespectrum.htm"
toc_path: "Modelling, data and results|Environment"
source_hash: "bbefb7a2abb9cc5369f7e44721abbe8673fbe837.html"
topics: [environment, waves, random waves, wave spectra, Ochi-Hubble, double-peaked spectra, swell, wind-generated waves]
entities_referenced: ["Environment"]
concepts_referenced: ["Ochi-Hubble spectrum", "double peaked spectra", "significant wave height", "modal frequency", "shape parameter lambda", "wave trains"]
related_pages: ["orcflex/source-summaries/Environment,Dataforrandomwaves.md", "orcflex/source-summaries/Wavetheory.md", "orcflex/source-summaries/Environment,Wavedata.md"]
last_ingested: "2026-05-05"
---
# Environment: Data for Ochi-Hubble spectrum

## Summary
The Ochi-Hubble spectrum is a double-peaked formulation enabling representation of sea states combining both a remotely generated swell and local wind-generated waves. It is the sum of two component spectra, each parameterised by a significant wave height, modal frequency, and shape parameter. Two modes are available: automatic (OrcaFlex determines the most probable parameters from $H_s$ alone) or specified (user defines all spectral parameters). A warning notes that the spectrum makes no allowance for wave component directionality, and that using two separate OrcaFlex wave trains is more appropriate for bi-directional seas.

## Key Content

The Ochi-Hubble formulation allows double peaked spectra to be set up, enabling you to represent sea states that include both a remotely generated swell and local wind-generated waves.

### H$_s$ and T$_z$

$H_s$ is the significant wave height, $T_z$ the zero crossing period. The behaviour of these data items is governed by the option for setting the spectral parameters: with the automatic option you define $H_s$ only, and appropriate spectral parameters and the resulting $T_z$ value are calculated by OrcaFlex; while the specified option allows you define all the spectral parameters explicitly, and have OrcaFlex calculate the resulting $H_s\text{ and }T_z$.

### H$_{s1}$, f$_{m1}$, $\lambda_1$, H$_{s2}$, f$_{m2}$ and $\lambda_2$

The Ochi-Hubble spectrum is the sum of two component spectra, each of which is specified by a set of three parameters: $H_{s1},f_{m1},\lambda_1$ for the lower frequency component and $H_{s2},f_{m2},\lambda_2$ for the higher frequency component.

Parameters $H_{s1}\text{ and }H_{s2}$ are the significant wave heights of the component spectra; the overall significant wave height is then $H_s = (H_{s1}^2+H_{s2}^2)^{1/2}$. Parameters $f_{m1}\text{ and }f_{m2}$ are the modal frequencies of the two spectra. Finally, $\lambda_1\text{ and }\lambda_2$ are shape parameters that, in each case, control the extent to which the spectral energy is concentrated around the modal frequency -- larger values give more sharply-peaked spectra.

These spectral parameters can be given in two ways.

1. **Automatic**. You define $H_s$, and OrcaFlex determines the most probable spectral parameters for that value of $H_s$ and the resulting $T_z$ value, based on the Ochi-Hubble paper, table 2b.
2. **Specified**. You define all the spectral parameters explicitly, and OrcaFlex calculates the resulting $H_s\text{ and }T_z$.

| | |
|---|---|
| **Notes:** | The modal frequency of the first component, f$_{m1}$, must be less than that of the second, f$_{m2}$. It is also recommended that f$_{m2}$ is greater than 0.096. |
| | The significant wave height of the first component, H$_{s1}$, should normally be greater than that of the second, H$_{s2}$, since most of the wave energy tends to be associated with the lower frequency component. |

| | |
|---|---|
| **Warning:** | The Ochi-Hubble spectrum makes no allowance for the directionality of the swell and wind components of the sea state but, in reality, the separate components frequently come from different directions. It is therefore more appropriate to model a bi-directional two-peaked sea state using two separate OrcaFlex wave trains, one for the swell component and one for the local wind generated component. |

## Cross-References
- [[Waves,Wavespectra.md|Wave spectra]] -- Ochi-Hubble formulation (not yet ingested)
- [[Environment,Dataforrandomwaves.md|Environment: Data for random waves]] -- common random wave data
- [[Environment,Wavedata.md|Environment: Wave data]] -- wave trains
- [[Referencesandlinks.md|References and links]] -- Ochi-Hubble, 1976 (not yet ingested)
