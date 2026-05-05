---
title: "Vessel theory: Current and wind loads"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseltheory,Currentandwindloads.htm"
toc_path: "Theory|Vessel theory"
source_hash: "48db746db2a18054aa8d66d598edb7d08a7df5f1.html"
topics: ["theory", "vessel", "current", "wind", "OCIMF", "drag", "yaw-rate"]
entities_referenced: ["Vessel"]
concepts_referenced: ["OCIMF", "current-load", "wind-load", "yaw-rate-drag", "slow-drift-damping"]
related_pages: ["orcflex/source-summaries/Vesseltypes,Currentandwindloads.md", "orcflex/source-summaries/Vesseltheory,Framesofreference.md", "orcflex/source-summaries/Modellingvesselslowdrift.md"]
last_ingested: "2026-05-05"
---
# Vessel theory: Current and wind loads

## Summary
Describes how OrcaFlex calculates current and wind drag loads on vessels using the OCIMF method extended for moving vessels. Covers drag due to translational relative velocity (all 6 DOFs) and drag due to yaw rate. These loads are a key source of damping for vessel slow drift modelling.

## Key Content

### Drag loads due to translational relative velocity

Standard OCIMF method, extended for a moving vessel: uses relative translational velocity of current/wind past the vessel at the load origin. The relative velocity includes low frequency primary motion but NOT wave frequency or superimposed motion.

OrcaFlex extends the OCIMF method from surge/sway/yaw to include heave, roll, and pitch loads.

\begin{equation}
\begin{aligned}
f_\mathrm{x} &= \tfrac12\ C_\mathrm{surge}\ \rho\ \lvert\vec{v}\rvert^2 A_\mathrm{surge} \\
f_\mathrm{y} &= \tfrac12\ C_\mathrm{sway}\ \rho\ \lvert\vec{v}\rvert^2 A_\mathrm{sway} \\
f_\mathrm{z} &= \tfrac12\ C_\mathrm{heave}\ \rho\ \lvert\vec{v}\rvert^2 A_\mathrm{heave} \\
m_\mathrm{x} &= \tfrac12\ C_\mathrm{roll}\ \rho\ \lvert\vec{v}\rvert^2 A_\mathrm{roll} \\
m_\mathrm{y} &= \tfrac12\ C_\mathrm{pitch}\ \rho\ \lvert\vec{v}\rvert^2 A_\mathrm{pitch} \\
m_\mathrm{z} &= \tfrac12\ C_\mathrm{yaw}\ \rho\ \lvert\vec{v}\rvert^2 A_\mathrm{yaw}
\end{aligned}
\end{equation}

Where:
- $C_\mathrm{surge}$, etc. are coefficients for the relative wind/current direction to low frequency vessel heading
- $\rho$ is water density (current) or air density (wind)
- $\vec{v}$ is relative velocity at the load origin (includes low frequency primary motion)
- $A_\mathrm{surge}$, etc. are areas and area moments

> **Notes:**
> - OCIMF method is intended for tankers but can apply to other vessel types with suitable data
> - Wind load only included if "include wind loads on vessels" is enabled
> - OCIMF standard: $A_\mathrm{yaw}{=}L^2D$ for current, $A_\mathrm{yaw}{=}L A_\mathrm{sway}$ for wind
> - For current, $A_\mathrm{surge}{=}A_\mathrm{sway}{=}LD$

> **Warning:** Current and wind loads are for surface vessels; not suitable for submerged vessels.

### Drag loads due to yaw rate

Wind yaw rate drag is negligible (omitted). For current, modelled as:
\begin{equation}
\begin{aligned}
f_\mathrm{x} &= \tfrac12\ \rho\ \lvert\omega\rvert\ \omega\ K_\mathrm{surge} \\
f_\mathrm{y} &= \tfrac12\ \rho\ \lvert\omega\rvert\ \omega\ K_\mathrm{sway} \\
m_\mathrm{z} &= \tfrac12\ \rho\ \lvert\omega\rvert\ \omega\ K_\mathrm{yaw}
\end{aligned}
\end{equation}

Where $\omega$ is vessel yaw rate (low frequency primary motion), $K_\mathrm{surge}, K_\mathrm{sway}, K_\mathrm{yaw}$ are yaw rate drag factors.

> **Warning:** Danger of double-counting with manoeuvring load. If both included, ensure yaw rate drag factors only include viscous contributions.

### Interaction with sway rate
Further complications arise when vessel is both swaying and yawing. OrcaFlex does **not** include this interaction effect due to lack of consensus on modelling. Use yaw rate drag factors appropriate to the modelled conditions.

## Cross-References
- [[Vesseltypes,Currentandwindloads.md|Vessel types: Current and wind loads]] — data input
- [[Vesseltheory,Framesofreference.md|Frames of reference]] — coordinate systems
- [[Modellingvesselslowdrift.md|Modelling vessel slow drift]] — damping effects context
- [[Vesseltheory,Manoeuvringload.md|Manoeuvring load]] — related load model
