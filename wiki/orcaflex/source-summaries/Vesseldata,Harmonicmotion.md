---
title: "Vessel data: Harmonic motion"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseldata,Harmonicmotion.htm"
toc_path: "Modelling, data and results|Vessels|Vessel data"
source_hash: "pages/5fbb2f095bae13140416a66fadca177573333d8a.html"
topics: ["vessel", "harmonic motion", "superimposed motion", "slow drift", "RAOs", "sinusoidal", "phase", "period"]
entities_referenced: ["Vessel", "Vessel Type"]
concepts_referenced: ["harmonic motion", "superimposed motion", "displacement RAOs", "slow drift", "Froude scaling", "simulation time origin", "phase lag"]
related_pages: ["Vesseldata.md", "Vesseldata,Calculationdata.md", "Vesseltypes,RAOs.md", "Vesselmodellingoverview.md", "Modellingvesselslowdrift.md"]
last_ingested: "2026-05-05"
---
# Vessel data: Harmonic motion

## Summary
This page describes the harmonic motion data, applied when the vessel's superimposed motion is set to **RAOs + harmonics**. It allows definition of single-period sinusoidal motions (period, amplitude, and phase lag for each of the 6 degrees of freedom) in addition to any wave-generated motion from displacement RAOs. This is commonly used to model pre-calculated vessel slow drift. A warning notes that changing the vessel initial position or wave data requires corresponding adjustment of slow drift phases.

## Key Content

### Overview
The harmonic motion data apply if the vessel's superimposed motion is **RAOs + harmonics**, allowing you to define a number of harmonic motions of the vessel.

These harmonic motions are in addition to any wave-generated motion resulting from the RAO data, so if you only want the wave-generated motion then you should set the number of harmonic motions to zero.

### Harmonic motion definition
Each harmonic motion is a single-period sinusoidal motion of the vessel, defined by:

1. the **period** of the harmonic motion; this applies to all 6 degrees of freedom,
2. the **amplitude** and **phase** lag of the motion for each of the 6 degrees of freedom of the vessel. If you are modelling slow drift, the amplitudes for heave, roll and pitch will usually be set to zero.

### Amplitude and phase conventions
The harmonic motion amplitudes (unlike the RAO responses of the vessel) are **not** relative to a wave amplitude -- they are given directly in length units (for surge, sway and heave) or degrees (for roll, pitch and yaw). Similarly, the phases are not relative to the phase of a wave -- they are the phase **lags** from the simulation time origin, $t{=}0$, until the maximum harmonic motion occurs. More precisely, the harmonic motion phase is given by

\begin{equation}
    360\, [ (t_\textrm{max}/p) \bmod 1]
\end{equation}

where $p$ is the period of the harmonic motion and $t_\textrm{max}$ is the simulation time at which you want the maximum of the motion to occur.

The whole of the harmonic motion is applied at the displacement RAO origin, subject to any Froude scaling on vessel length.

### Slow drift warning
**Warning:** Harmonic motions can be used to model pre-calculated vessel slow drift. If you do so, and you move the vessel's initial position in the wave direction, or you change the data for the waves, then you will normally also have to adjust the phases of the slow drift. This is because such changes affect the simulation time at which a particular part of the wave train will reach the vessel and hence will also affect the simulation time at which maximum slow drift motion is achieved.

## Cross-References
- [[Vesseldata.md|Vessel data]] — main vessel data form and initial position
- [[Vesseldata,Calculationdata.md|Calculation data]] — superimposed motion settings
- [[Vesseltypes,RAOs.md|RAOs]] — displacement RAO data and RAO origin
- [[Vesselmodellingoverview.md|Vessel modelling overview]] — how superimposed motion fits with primary motion
- [Modellingvesselslowdrift.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/Modellingvesselslowdrift.htm) — modelling vessel slow drift
