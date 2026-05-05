---
title: "Line theory: Calculation stage 4 torsion moments"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linetheory,Calculationstage4torsionmoments.htm"
toc_path: "Theory|Line theory"
source_hash: "3099fd04c5681c50ee3cb6f29cc57eb54ab44527.html"
topics: ["theory", "line", "torsion", "twist", "torsional-stiffness", "torque"]
entities_referenced: ["Line"]
concepts_referenced: ["torsional-stiffness", "twist-angle", "binormal-rotation", "segment-orientation", "tension-torque-coupling"]
related_pages: ["orcflex/source-summaries/Linetheory,Structuralmodeldetails.md", "orcflex/source-summaries/Linetheory,Calculationstage1tensionforces.md", "orcflex/source-summaries/Linetheory,Calculationstage2bendmoments.md"]
last_ingested: "2026-05-05"
---
# Line theory: Calculation stage 4 torsion moments

## Summary
Stage 4 calculates the torque moment from torsion (if torsion is included). First determines segment end orientations $\vec{s}_\mathrm{x_1}$, $\vec{s}_\mathrm{y_1}$, $\vec{s}_\mathrm{x_2}$, $\vec{s}_\mathrm{y_2}$ by rotating node frames through the bend angle about the binormal (a twist-free rotation), then computes the twist angle between them. Covers linear and nonlinear torsional stiffness.

## Key Content

### Determining segment end orientations
$\vec{s}_\mathrm{x_2}$ and $\vec{s}_\mathrm{y_2}$ at one end are found by rotating the adjacent node orientation $\mathbf{N}_\mathrm{xyz}$ until its $z$-direction aligns with $\vec{s}_\mathrm{z}$. This rotation is through angle $\alpha_2$ about the binormal — a bending-only rotation involving no twisting.

$\vec{s}_\mathrm{x_1}$ and $\vec{s}_\mathrm{y_1}$ at the other end are derived similarly from the node at that end.

### Twist angle
$\tau$ = angle between $\vec{s}_\mathrm{x_1}$ and $\vec{s}_\mathrm{x_2}$ (also between $\vec{s}_\mathrm{y_1}$ and $\vec{s}_\mathrm{y_2}$). The two end orientations differ by just this twist.

### Linear torsional stiffness
Torque moment vector $\vec{m}$ about the segment axial direction $\vec{s}_\mathrm{z}$:

\begin{equation}
\lvert \vec{m} \rvert = k\ \frac{\tau}{l_0} + k_\mathrm{tt}\ \epsilon + c\ \dot{\tau}
\end{equation}

Where:
- $k=$ torsional stiffness
- $\tau=$ segment twist angle (radians)
- $l_0=$ unstretched segment length
- $\dot{\tau}=$ rate of twist (radians/second)
- $k_\mathrm{tt}=$ tension/torque coupling
- $\epsilon=$ total mean axial strain (from stage 1)
- $c = \frac{\lambda_\mathrm{t}}{100}\ c_\textrm{crit}$
- $c_\textrm{crit} = \sqrt{\frac{2 I_\mathrm{z} k}{l_0}}$
- $I_\mathrm{z}=$ rotational moment of inertia about segment axis (structural mass only — contents do NOT twist with pipe)

### Nonlinear torsional stiffness
\begin{equation}
\lvert \vec{m} \rvert = T(\tau/l_0) + k_\mathrm{tt}\ \epsilon + c\ \dot{\tau}
\end{equation}

$T$ is the twist/torque function from variable data, supporting elastic or hysteretic behaviour (analogous to hysteretic bending). Can also be defined via external function.

> **Notes:** Numerical damping only with explicit integration. For nonlinear stiffness, $k_\mathrm{nom}$ (stiffness at zero twist) replaces $k$ in $c_\textrm{crit}$.

### Application
Torque moment is applied (opposite signs) to nodes at each segment end.

## Cross-References
- [[Linetheory,Calculationstage1tensionforces.md|Stage 1: Tension forces]] — axial strain $\epsilon$
- [[Linetheory,Calculationstage2bendmoments.md|Stage 2: Bend moments]] — bend angle $\alpha$
- [[Linetheory,Structuralmodeldetails.md|Structural model details]] — torsional spring-damper
- [[Linedata.md|Line data]] — torsion inclusion toggle
