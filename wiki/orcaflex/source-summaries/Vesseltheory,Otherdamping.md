---
title: "Vessel theory: Other damping"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseltheory,Otherdamping.htm"
toc_path: "Theory|Vessel theory"
source_hash: "f565bef326c445d3a5b9c3eda16746977c411b5a.html"
topics: ["vessel theory", "other damping", "linear damping", "quadratic damping", "cross-flow drag", "circular symmetry", "primary motion", "wave frequency", "low frequency"]
entities_referenced: ["Vessel", "Vessel type"]
concepts_referenced: ["other damping", "linear damping coefficient", "quadratic damping coefficient", "cross-flow drag model", "circular symmetry", "primary motion velocity", "degrees of freedom"]
related_pages: ["Vesseltheory,Currentandwindloads.md", "Vesseldata,Calculationdata.md", "Linetheory,Hydrodynamicandaerodynamicloads.md", "Vesseltypes.md"]
last_ingested: "2026-05-05"
---
# Vessel theory: Other damping

$\newcommand{\vx}{v_\mathrm{x}}$
$\newcommand{\vy}{v_\mathrm{y}}$
$\newcommand{\vz}{v_\mathrm{z}}$
$\newcommand{\vh}{v_\mathrm{h}}$
$\newcommand{\wx}{\omega_\mathrm{x}}$
$\newcommand{\wy}{\omega_\mathrm{y}}$
$\newcommand{\wz}{\omega_\mathrm{z}}$
$\newcommand{\wh}{\omega_\mathrm{h}}$

## Summary

This page describes the "other damping" load on a vessel, which is the sum of linear and quadratic damping terms computed from user-specified other damping coefficients. The velocity components used depend on whether the damping is calculated from wave frequency, low frequency, or total primary motion. The damping model differs based on vessel type symmetry: for non-circular vessels, each DOF is treated independently; for circular vessels, the quadratic term uses a cross-flow drag model.

## Key Content

The other damping load on the vessel is the sum of linear and quadratic terms that are calculated using the other damping coefficients specified on the vessel type data form. It is only calculated if other damping is included on the vessel data form.

The velocity vectors used in the calculation, the translational velocity, $\vec{v}$, and angular velocity, $\vec{\omega}$, depend on the value specified for other damping calculated from primary, as follows:

1. **Wave frequency motion**: $\vec{v}$ and $\vec{\omega}$ are the wave frequency part of the vessel primary motion velocity relative to the earth, at the reference origin.
2. **Low frequency motion**: $\vec{v}$ and $\vec{\omega}$ are the low frequency part of the vessel primary motion velocity relative to the earth, at the reference origin.
3. **Total motion**: $\vec{v}$ and $\vec{\omega}$ are the vessel primary motion velocity relative to the earth, at the reference origin.

The damping load is applied at the reference origin.

The damping model used depends on the vessel type symmetry, as follows.

If the symmetry is not **circular** then the damping model treats each degree of freedom independently, and the damping force $(\fx,\fy,\fz)$ and moment $(\mx,\my,\mz)$ are given by
\begin{equation}
    \begin{aligned}
        \fx &= -L\urm{surge} \vx - Q\urm{surge} \vx\lvert \vx\rvert \\
        \fy &= -L\urm{sway} \vy - Q\urm{sway} \vy\lvert \vy\rvert \\
        \fz &= -L\urm{heave} \vz - Q\urm{heave} \vz\lvert \vz\rvert \\
        \mx &= -L\urm{roll} \wx - Q\urm{roll} \wx \lvert \wx \rvert \\
        \my &= -L\urm{pitch} \wy - Q\urm{pitch} \wy \lvert \wy \rvert \\
        \mz &= -L\urm{yaw} \wz - Q\urm{yaw} \wz \lvert \wz \rvert
    \end{aligned}
\end{equation}
where

- $L$ and $Q$ are the linear and quadratic other damping coefficients, respectively
- subscripts $x, y, z$ denote the axes of the other damping frame of reference.

If the vessel type symmetry is **circular**, then the quadratic term is instead applied as a cross-flow drag model, with a vertical axis, so
\begin{equation}
    \begin{aligned}
        \fx &= -L\urm{surge} \vx - Q\urm{surge} \vx\lvert \vh\rvert \\
        \fy &= -L\urm{sway} \vy - Q\urm{sway} \vy\lvert \vh\rvert \\
        \fz &= -L\urm{heave} \vz - Q\urm{heave} \vz\lvert \vz\rvert \\
        \mx &= -L\urm{roll} \wx - Q\urm{roll} \wx \lvert \wh \rvert \\
        \my &= -L\urm{pitch} \wy - Q\urm{pitch} \wy \lvert \wh \rvert \\
        \mz &= -L\urm{yaw} \wz - Q\urm{yaw} \wz \lvert \wz \rvert
    \end{aligned}
\end{equation}
where
\begin{align}
    \vh &= (\vx, \vy, 0)\ \text{ is the horizontal vector component of }\vec{v} \\
    \wh &= (\wx, \wy, 0)\ \text{ is the horizontal vector component of }\vec{\omega}
\end{align}
The axes used when the other damping loads are applied are those of the other damping frame of reference.

## Cross-References

- [[Vesseldata,Calculationdata.md|Vessel data: Calculation data]] — included effects, primary motion definition
- [[Linetheory,Hydrodynamicandaerodynamicloads.md|Line theory: Hydrodynamic and aerodynamic loads]] — cross-flow drag model
- Source pages not yet in wiki: Vesseltypes,Otherdamping.htm — damping coefficients and reference frame; Vesseltypes,Conventions.htm — vessel type symmetry conventions.
