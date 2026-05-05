---
title: "Vessel theory: RAOs and phases"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseltheory,RAOsandphases.htm"
toc_path: "Theory|Vessel theory"
source_hash: "9bde6e329f5dee52f89a0fc9069b86acfda4d501.html"
topics: ["theory", "vessel", "RAO", "displacement-RAO", "wave-load-RAO", "phase", "conventions"]
entities_referenced: ["Vessel"]
concepts_referenced: ["RAO", "displacement-RAO", "wave-load-RAO", "phase-conventions", "vessel-motions"]
related_pages: ["orcflex/source-summaries/Vesseltheory,Framesofreference.md", "orcflex/source-summaries/Vesseltypes,RAOs.md", "orcflex/source-summaries/Vesseltypes,Conventions.md"]
last_ingested: "2026-05-05"
---
# Vessel theory: RAOs and phases

## Summary
Covers displacement RAOs (response amplitude operators) and wave load RAOs for vessel motions in waves. Details the Orcina convention ($x = R a \cos(\omega t - \phi)$ with phase lag from wave crest), the 5 key convention questions to verify for input data, and the right-handed output convention OrcaFlex uses for all results.

## Key Content

### Displacement RAOs
Each displacement RAO defines vessel response for one DOF to one wave direction and period. Consists of amplitude (vessel motion amplitude / wave amplitude) and phase (timing relative to wave).

**Example:** Surge RAO of 0.5 in wave height 4m means vessel surges -1m to +1m. Pitch RAO of 0.5°/m means vessel pitches -1° to +1°.

RAOs vary with: vessel type, draught, wave direction, forward speed, wave period/frequency.

### Orcina RAO convention
Uses amplitude of response per unit wave amplitude, with phase **lag** from the time the wave **crest** passes the RAO origin until maximum positive excursion:

\begin{equation}
x = R\ a\ \cos(\omega t - \phi)
\end{equation}

Where:
- $x$ = vessel displacement (length units for surge/sway/heave, degrees for roll/pitch/yaw)
- $a$, $\omega$ = wave amplitude and frequency
- $R$, $\phi$ = RAO amplitude and phase

### Input data conventions — 5 things to verify

1. **Coordinates**: RAO origin and phase origin relative to vessel origin
2. **Wave direction**: OrcaFlex uses 0° = waves from astern, 90° = starboard side
3. **Coordinate system**: Which direction is positive for each DOF
4. **Rotational RAO units**: Degrees/metre, degrees/degree of wave slope, etc.
5. **Phase convention**: Lag vs lead, reference time

### OrcaFlex results convention (right-handed)

| DOF | Positive direction |
|-----|-------------------|
| Surge | Forward |
| Sway | To port |
| Heave | Up |
| Roll | Starboard down |
| Pitch | Bow down |
| Yaw | Bow to port |

### Wave load RAOs
Instead of directly specifying vessel motion, wave load RAOs define the force/moment a wave exerts on the vessel. OrcaFlex then solves the equation of motion using these forces plus mass/inertia and other loads.

**Example:** Surge force RAO of 300 kN/m in wave height 6m → surge force varying -900kN to +900kN.

Rotational wave load RAOs must be per unit wave amplitude (moment per unit length dimensions).

## Cross-References
- [[Vesseltheory,Framesofreference.md|Frames of reference]] — coordinate systems
- [[Vesseltypes,RAOs.md|Vessel types: RAOs]] — RAO data input
- [[Vesseltypes,Conventions.md|Vessel types: Conventions]] — RAO convention options
- [[Vessels.md|Vessels]] — vessel object overview
