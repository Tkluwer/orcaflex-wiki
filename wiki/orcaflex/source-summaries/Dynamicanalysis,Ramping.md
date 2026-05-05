---
title: "Dynamic analysis: Ramping"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Dynamicanalysis,Ramping.htm"
toc_path: "Theory|Dynamic analysis"
source_hash: "c55ef53dd054ea122461514e9e2c1a3d470d6483.html"
topics: ["dynamics", "ramping", "build-up", "simulation", "transients", "VIV"]
entities_referenced: ["Line", "Vessel"]
concepts_referenced: ["ramping", "build-up", "simulation-stages", "VIV", "transient-response", "ramping-down"]
related_pages: ["Dynamicanalysis.md", "Generaldata,Analysis.md", "Timedomainmodels.md", "Morison'sequation.md"]
last_ingested: "2026-05-05"
---
# Dynamic analysis: Ramping

## Summary
This page describes the ramping function used during the build-up period of a time domain simulation in OrcaFlex. Ramping smoothly increases wave dynamics, vessel motions, and optionally current and line feeding payout rate from zero to their full values, reducing transient responses. The page presents the mathematical form of the ramp factor including its special properties (monotonic increase, zero first and second derivatives at endpoints) and covers both ramping up and ramping down, as well as special uses in VIV models, wind, turbine shaft rotation, and constraint imposed motion.

## Key Content

### Purpose
Simulation time can be reduced by using a build-up period at the beginning of the simulation. During the build-up period, wave dynamics, vessel motions and, optionally, current and line feeding payout rate are increased smoothly from zero to their full value. This gives a gentle start, reducing transient responses and avoiding the need for long simulation runs.

The duration of the build-up period should normally be set to at least one wave period.

OrcaFlex models default to having a build-up period in their first simulation stage. This can be customised or turned off by setting the data that defines the ramp. For the default build-up, **negative time indicates the build-up period**: time before zero is build-up, time after zero is normal simulation with full specified excitation.

### Special applications
When using a **time domain VIV model**, ramping is also used to smooth the handover from the standard Morison drag force applied in statics to the force given by the VIV model.

In certain modes (documented individually), the ramp is utilised for: **wind speed**, **turbine shaft rotation**, and **constraint imposed motion**.

### Ramping factor equation
The ramping factor, $R$, is calculated as:

\begin{equation}
    R = r^3 (6r^2 -15r + 10)
\end{equation}

where $r$ is the proportion of the ramp completed at time $t$, given by:

\begin{equation}
    r =
    \begin{cases}
        0                  &{\text{ for } t \leq t_s} \\
        \dfrac{t - t_s}{t_e - t_s} &{\text{ for } t_s \lt t \lt t_e} \\
        1                  &{\text{ for } t \geq t_e}
    \end{cases}
\end{equation}

with $t_s$ the ramp start time and $t_e$ the ramp finish time.

> **Note:** The form of $R$ has been chosen specifically so that it increases monotonically from 0 to 1, as $r$ varies between 0 and 1, and that its first and second derivatives are both zero when $r{=}0$ and $r{=}1$. The zero derivatives are important to ensure smooth transitions between statics and dynamics, and between the build-up period and the rest of the simulation.

### Ramping down
The above definition of $r$ applies in the usual case where $t_s \leq t_e$. It is also possible to have $t_s \gt t_e$, which corresponds to **ramping down** instead of up. In this case, $r$ is given by:

\begin{equation}
    r =
    \begin{cases}
        1                  &{\text{ for } t \leq t_e} \\
        \dfrac{t - t_s}{t_e - t_s} &{\text{ for } t_e \lt t \lt t_s} \\
        0                  &{\text{ for } t \geq t_s}
    \end{cases}
\end{equation}

## Cross-References
- [[Dynamicanalysis.md|Dynamic analysis]] -- simulation stages and build-up period context
- [[Generaldata,Analysis.md|General data: Analysis]] -- ramp start time, ramp finish time, and analysis stages
- [[Timedomainmodels.md|Time domain models]] -- VIV model ramping
- [[Morison'sequation.md|Morison's equation]] -- standard Morison drag force
- [[Environment,Currentdata.md]] -- current ramp
- [[Modellinglinefeeding.md]] -- line feeding payout rate
- [[Environment,Winddata.md]] -- wind speed ramping
- [[Turbinedata,Generator.md]] -- turbine shaft rotation ramping
- [[Constraints,Imposedmotion.md]] -- constraint imposed motion ramping
