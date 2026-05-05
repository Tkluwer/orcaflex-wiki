---
title: "Environment: Data for JONSWAP and ISSC spectra"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Environment,DataforJONSWAPandISSCspectra.htm"
toc_path: "Modelling, data and results|Environment"
source_hash: "c4320ac03965d0264635fd7804c7730aa001a6a7.html"
topics: [environment, waves, random waves, wave spectra, JONSWAP, ISSC, Bretschneider, Pierson-Moskowitz, spectral parameters, peak enhancement factor]
entities_referenced: ["Environment"]
concepts_referenced: ["JONSWAP spectrum", "ISSC spectrum", "Bretschneider spectrum", "modified Pierson-Moskowitz", "significant wave height", "zero crossing period", "spectral peak period", "spectral peak frequency", "peak enhancement factor gamma", "spectral width parameters", "spectral energy parameter alpha"]
related_pages: ["orcflex/source-summaries/Environment,Dataforrandomwaves.md", "orcflex/source-summaries/Wavetheory.md"]
last_ingested: "2026-05-05"
---
# Environment: Data for JONSWAP and ISSC spectra

## Summary
This page details how to define the JONSWAP and ISSC (Bretschneider/modified Pierson-Moskowitz) spectra in OrcaFlex. The ISSC spectrum requires only $H_s$ and one of the linked parameters $\{T_z, T_p, f_m\}$. The JONSWAP spectrum supports three modes: automatic (OrcaFlex calculates all parameters from $H_s$ and $T_z$), partially specified ($H_s$, one of $\{T_z, T_p, f_m\}$, and $\gamma$), and fully specified (all spectral parameters entered explicitly). Important ordering rules apply when setting partially-specified parameters.

## Key Content

### Setting the data

The ISSC spectrum is defined by giving $H_s$ and one of the linked parameters $\{T_z, T_p, f_m\}$. The remaining spectral parameters are not editable: OrcaFlex calculates them automatically.

For the JONSWAP spectrum you have a number of options for setting the spectral parameters.

1. **Automatic**. You define $H_s$ and $T_z$, and OrcaFlex calculates all the other parameters.
2. **Partially specified**. You define $H_s$, one of the linked parameters $\{T_z, T_p, f_m\}$, and $\gamma$, and OrcaFlex calculates the remaining parameters.
3. **Fully specified**. You define all the spectral parameters ($\gamma$, $\alpha$, $\sigma_1$, $\sigma_2$, and either $T_p$ or $f_m$); OrcaFlex calculates $H_s$ and $T_z$.

**Note:** For the partially specified option, when $\gamma$ is modified OrcaFlex does not change $T_z$ but updates $T_p$ (and $f_m = 1/T_p$). This means that if you wish to specify the spectrum using $\gamma$ and $T_p$, you must first specify $\gamma$, and then $T_p$.

### Spectral parameters

#### H$_s$, T$_z$, f$_m$, T$_p$

$H_s$ is the significant wave height. $T_z$ is the zero crossing period. $T_p$ and $f_m\ ({=}1/T_p)$ are the spectral peak period and peak frequency, i.e. those with largest spectral energy.

For the ISSC spectrum, $T_z,T_p,\text{ and }f_m$ are interdependent: setting the value of any one of them sets the other two to match.

For the JONSWAP spectrum,

1. automatic parameters mean that you set $H_s$ and $T_z$, and OrcaFlex calculates $T_p\text{ and }f_m$.
2. with partially-specified parameters, $T_z,T_p,\text{ and }f_m$ are interdependent, so setting any one of them sets the other two accordingly. You must also set the (independent) value of $H_s$.
3. fully-specified parameters require that you set one of the interdependent values $T_p\text{ and }f_m$, from which OrcaFlex calculates $H_s\text{ and }T_z$.

#### Peak enhancement factor ($\gamma$)

For the ISSC spectrum, $\gamma{=}1$ always.

For the JONSWAP spectrum, if automatic parameters are chosen, $\gamma$ is calculated using formulae given by Isherwood, 1987; otherwise you can choose the value yourself.

If you use partially-specified parameters, you must take care with the order in which you set parameters. The relationship between $T_z\text{ and }T_p$ (or $f_m$) depends on $\gamma$, so if you change the value of $\gamma$ OrcaFlex must update either $T_z$ or both of $\{T_p,f_m\}$. We choose the latter, keeping the value of $T_z$ constant. Consequently, you must set $\gamma$ before setting either $T_p\text{ or }f_m$.

#### Spectral width parameters ($\sigma_1$, $\sigma_2$)

These only apply to the JONSWAP spectrum. With the fully-specified parameters option, you can choose these values; otherwise, they are fixed at the standard values of $\sigma_1{=}0.07$, $\sigma_2{=}0.09$.

#### Spectral energy parameter ($\alpha$)

For the ISSC spectrum $\alpha$ is calculated to give a sea state with the given $H_s$ and $T_z$.

For the JONSWAP spectrum, with the fully-specified parameters option, you can define $\alpha$ and OrcaFlex will report the corresponding $H_s$; otherwise, OrcaFlex calculates $\alpha$ to give a sea state with the specified $H_s$ and $T_z$.

## Cross-References
- [[Waves,Wavespectra.md|Wave spectra]] -- ISSC and JONSWAP spectral formulations (not yet ingested)
- [[Environment,Dataforrandomwaves.md|Environment: Data for random waves]] -- common random wave data
- [[Wavetheory.md|Wave theory]] -- spectral discretisation
- [[Referencesandlinks.md|References and links]] -- Isherwood, 1987 (not yet ingested)
