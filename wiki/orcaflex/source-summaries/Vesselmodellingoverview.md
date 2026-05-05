---
title: "Vessel modelling overview"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesselmodellingoverview.htm"
toc_path: "Modelling, data and results|Vessels"
source_hash: "pages/7f864a2165c6ccc235ca3537ddec3e9b63ff7745.html"
topics: ["vessel", "modelling overview", "primary motion", "superimposed motion", "time domain", "frequency domain", "low frequency", "wave frequency", "included effects", "load effects"]
entities_referenced: ["Vessel", "Vessel Type"]
concepts_referenced: ["primary motion", "superimposed motion", "low frequency motion", "wave frequency motion", "included effects", "displacement RAOs", "wave load RAOs", "wave drift QTFs", "sum frequency QTFs", "added mass and damping", "manoeuvring load", "other damping", "current load", "wind load", "wave drift damping", "dividing period", "filtering", "QTF modification", "frequency domain analysis", "time domain analysis"]
related_pages: ["Vessels.md", "Vesseldata,Calculationdata.md", "Vesseltypes,RAOs.md", "Vesseltypes,WavedriftandsumfrequencyQTFs.md", "Vesseltypes,Stiffness,addedmassanddamping.md", "Vesseltypes,Otherdamping.md", "Vesseltypes,Currentandwindloads.md", "Vesseldata,Prescribedmotion.md", "Vesseldata,Harmonicmotion.md", "Generaldata,Frequencydomain.md"]
last_ingested: "2026-05-05"
---
# Vessel modelling overview

## Summary
This page provides a high-level overview of how vessel motion is modelled in OrcaFlex, covering both time domain and frequency domain approaches. It explains the separation of low frequency (LF) and wave frequency (WF) motions, how primary and superimposed motion work together, which included load effects depend on which part of the primary motion, and provides typical modelling examples. The page also includes a frequency-domain table showing which load effects are associated with low frequencies, wave frequencies, or both.

## Key Content

### Introduction
Vessels can undergo various different types of motion, that fall broadly into two categories -- low frequency (LF) motions such as slow drift motion due to waves, wind, or driven motion due to vessel thrusters, and wave frequency (WF) motions such as response to wave loads. These two categories are implemented in different ways in the time domain and the frequency domain.

### Time domain vessel modelling
In many situations, both wave frequency and low frequency motion are present, and it may be useful to model them separately, with the wave frequency motion superimposed upon the low frequency motion. OrcaFlex enables this by providing two vessel motions, **primary motion** and **superimposed motion**, each of which is optional: when both are present they are applied concurrently, with the latter being (as the name suggests) superimposed on the former.

The primary and superimposed motions each take one of a number of different forms, and each (or even both) can be set to **none**, so for simple cases only one of the two motions need be used.

As an example, consider a ship being driven under power along a predetermined course. In the absence of waves it moves steadily along its course and this would be modelled using primary motion (probably set to **prescribed** or **time history**). But when waves are present the primary motion is augmented by wave-generated motion that would often be modelled in OrcaFlex as superimposed motion specified by **displacement RAOs**. OrcaFlex superimposes this latter motion on the primary motion to give the total combined motion of the vessel.

### Primary motion and included effects
You can choose which of many different types of vessel load are included in the analysis. The calculation of most of these loads is dependent on the motion of the vessel; in particular they depend only on the primary motion, not any superimposed motion. Furthermore, some of the load effects depend on only the low frequency part of the primary motion, some depend on only the wave frequency part of the primary motion, and some depend on the whole of the primary motion.

#### Effects using the whole of the primary motion
1. Added mass and radiation damping effects
2. Interpolation and phase of displacement RAOs.

These effects are calculated using the whole of the primary motion. They are therefore independent of the choice made for treatment of primary motion, and are not affected by the value of the dividing period if filtering of primary motion is in use.

#### Effects where a choice can be made
Some effects -- wave load RAOs, wave drift QTFs and sum frequency QTFs, and the wave phases for applying all of these -- depend on the choice of vessel calculation mode. They use:

1. low frequency primary motion, if calculation mode is set to **filtering**
2. the whole of the primary motion, if calculation mode is set to **QTF modification**.

#### Effects using part of the primary motion
1. **Wave drift damping** is calculated using the low frequency primary motion, since it is a low frequency effect.
2. **Manoeuvring load** is calculated using the low frequency primary motion, since it is a low frequency effect.
3. **Other damping** is calculated using the wave frequency, low frequency or total primary motion, as specified by the data.
4. **Current and wind loads** are calculated using the low frequency primary motion, since the current and wind load data are generally obtained from steady-state measurements or analysis.

Because the different loads depend on different parts of the primary motion, OrcaFlex has to be able to divide the primary motion into low frequency and wave frequency parts. So, when primary motion is used, you must also specify whether the primary motion is treated as all **low frequency**, all **wave frequency** or **both**. If you choose both, you must also define the dividing period that is used to filter the primary motion into its low frequency and wave frequency parts.

The range of excitation frequencies that are being modelled should be used to determine the appropriate dividing period.

1. If the vessel is subject only to wave frequency excitation, then primary motion should be treated as **wave frequency**.
2. If the vessel is subject only to low frequency excitation, then primary motion should be treated as **low frequency**.
3. If the vessel is subject to a range of excitation frequencies, covering both wave frequency and low frequency, then primary motion should be treated as **both** and an appropriate **dividing period** given.

### Typical examples of time domain vessel modelling
Here are some typical examples of how primary and superimposed motion can be combined to model various situations.

1. Primary motion set to **none** and superimposed motion set to **RAOs + harmonics** model a simple, steady (e.g. moored) vessel whose motion is due to the first-order wave effects only.
2. **Prescribed** or **time history** primary motion can be used to model a vessel being driven over a predetermined course, and the superimposed motion set to **RAOs + harmonics** to model the first-order wave-induced motion.
3. **Time history** primary motion or **time history** superimposed motion (but not usually both) can be used to completely specify the motion of a vessel.
4. **Calculated (6 DOF)** primary motion models the whole motion of a vessel, optionally including first-order wave loads and added mass and damping (these would normally be included), second-order wave loads, current and wind drag loads, applied loads. Loads from any connected lines or other objects are automatically included. In this case, the superimposed motion would normally be **none**, since all motion has already been accounted for in the primary motion.

**Note:** The combination of calculated (3 DOF or 6 DOF) primary motion with any superimposed motion is only permitted with the explicit time domain dynamics solution method.

### Frequency domain vessel modelling
In the frequency domain the separation of wave frequency and low frequency motion is more obvious, and is done in OrcaFlex by specifying the solution frequencies to be considered.

1. If **low frequency** solution frequencies are to be analysed, the vessel response is determined according to the specified low frequency motion.
2. If **wave frequency** solution frequencies are to be analysed, the vessel response is determined according to the specified wave frequency motion.

The various vessel load effects are associated with low frequencies, wave frequencies, or in some cases both low and wave frequencies:

| Load effect | Frequencies |
|---|---|
| Applied loads | Low and wave |
| Wave load (1st order) | Wave |
| Wave drift load (2nd order) | Low |
| Wave drift damping | Low |
| Sum frequency load (2nd order) | Not available in frequency domain |
| Added mass and damping | Low and wave |
| Manoeuvring load | Not available in frequency domain |
| Other damping | Low, wave or both, as specified by the data. |
| Current load | Low |
| Wind load | Low |

When a load effect is associated with wave frequencies only, it is not applied in a *low* frequency solve; likewise, a load effect associated only with low frequencies is not applied in a *wave* frequency solve. As well as the associations listed here, for a load effect to be applied it must also be selected in the list of included effects on the calculation page of the vessel data form.

**Note:** Even if an effect is selected for inclusion, that load will not be included if it is not associated with the solution frequency. For example, first-order wave loads are never included in a low frequency solve, irrespective of whether or not they are selected in the included effects list. Similarly, second-order wave drift load is never included in a wave frequency solve, irrespective of the included effects specification.

## Cross-References
- [[Vessels.md|Vessels]] — vessel objects overview
- [[Vesseldata,Calculationdata.md|Calculation data]] — primary motion, superimposed motion, included effects, calculation mode details
- [[Vesseltypes,RAOs.md|RAOs]] — displacement and load RAOs
- [[Vesseltypes,WavedriftandsumfrequencyQTFs.md|Wave drift and sum frequency QTFs]] — second order load data
- [[Vesseltypes,Stiffness,addedmassanddamping.md|Stiffness, added mass and damping]]
- [[Vesseltypes,Otherdamping.md|Other damping]]
- [[Vesseltypes,Currentandwindloads.md|Current and wind loads]]
- [[Vesseldata,Prescribedmotion.md|Prescribed motion]] — prescribed primary motion data
- [[Vesseldata,Harmonicmotion.md|Harmonic motion]] — harmonic superimposed motion data
- [[Generaldata,Frequencydomain.md|Frequency domain]] — solution frequencies configuration

External links referenced but not yet ingested as wiki pages:
- [Vesseltheory,RAOsandphases.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseltheory,RAOsandphases.htm) — RAO theory
- [Vesseltheory,Wavedriftandsumfrequencyloads.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseltheory,Wavedriftandsumfrequencyloads.htm) — second order load theory
- [Vesseltheory,Stiffness,addedmassanddamping.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseltheory,Stiffness,addedmassanddamping.htm) — added mass/damping theory
- [Vesseltheory,Manoeuvringload.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseltheory,Manoeuvringload.htm) — manoeuvring load theory
- [Vesseltheory,Otherdamping.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseltheory,Otherdamping.htm) — other damping theory
- [Vesseltheory,Currentandwindloads.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseltheory,Currentandwindloads.htm) — current/wind load theory
- [Generaldata,Dynamics.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/Generaldata,Dynamics.htm) — dynamics solution method
- [Generaldata,Explicitintegration.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/Generaldata,Explicitintegration.htm) — explicit time domain solution method
