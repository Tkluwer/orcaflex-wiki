---
title: "Line theory: Calculation stage 1 tension forces"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linetheory,Calculationstage1tensionforces.htm"
toc_path: "Theory|Line theory"
source_hash: "662cc73755407482de4496a920acb4652066bb6d.html"
topics: ["theory", "line", "tension", "axial-stiffness", "effective-tension", "numerical-damping"]
entities_referenced: ["Line"]
concepts_referenced: ["effective-tension", "axial-stiffness", "wall-tension", "Poisson-effect", "tension-torque-coupling", "hysteretic-stiffness", "static-dynamic-stiffness"]
related_pages: ["orcflex/source-summaries/Linetheory,Structuralmodeldetails.md", "orcflex/source-summaries/Linetheory,Calculationstage2bendmoments.md", "orcflex/source-summaries/Linetheory,Linepressureeffects.md", "orcflex/source-summaries/Linetheory,Treatmentofcompression.md"]
last_ingested: "2026-05-05"
---
# Line theory: Calculation stage 1 tension forces

## Summary
Stage 1 calculates the effective tension in each line segment via the axial spring-damper. Covers linear, nonlinear, and static-dynamic axial stiffness formulations, the Poisson ratio effect, torque coupling, and axial numerical damping.

## Key Content

### Effective tension
\begin{equation}
T_\mathrm{e} = T_\mathrm{w} + (p_\mathrm{o}a_\mathrm{o} - p_\mathrm{i}a_\mathrm{i})
\end{equation}

Where $T_\mathrm{w}$ is wall tension, $p_\mathrm{i}, p_\mathrm{o}$ are internal/external pressures, $a_\mathrm{i}, a_\mathrm{o}$ are internal/external cross-sectional stress areas.

### Linear axial stiffness
\begin{align}
T_\mathrm{w} &= EA\ \epsilon & &\text{(axial stiffness)} \\
    &- 2\ \nu\ (p_\mathrm{o}a_\mathrm{o} - p_\mathrm{i}a_\mathrm{i}) & &\text{(Poisson ratio effect)} \\
    &+ k_\mathrm{tt}\ \frac{\tau}{l_0} & &\text{(torque coupling)} \\
    &+ EA\ c\ \dot{l}\ \frac{1}{l_0} & &\text{(axial damping)}
\end{align}

Where:
- $EA=$ axial stiffness (effective Young's modulus × cross section area)
- $\epsilon = \text{total mean axial strain} = (l-\lambda l_0)/(\lambda l_0)$
- $l=$ instantaneous segment length, $\lambda=$ expansion factor, $l_0=$ unstretched length
- $\nu=$ Poisson ratio
- $k_\mathrm{tt}=$ tension/torque coupling
- $\tau=$ segment twist angle (radians)
- $c=$ damping coefficient ($\frac{\lambda_\mathrm{a}}{100}\ c_\textrm{crit}$)
- $c_\textrm{crit} = \sqrt{\frac{2ml_0}{EA}}$

> **Notes:** Effective tension can be negative (effective compression). Torque coupling only when torsion is included. Numerical damping only with explicit integration.

### Nonlinear axial stiffness
Wall tension terms use $T_\mathrm{w}^\textrm{air}(\epsilon)$ (the tension-strain function from variable data) and nominal stiffness $EA_\textrm{nom}$. Supports elastic, hysteretic (analogous to hysteretic bending), or external function models.

### Axial static-dynamic stiffness
Wall tension in air differs between static and dynamic analysis:
- **Static phase**: Uses user-specified static stiffness (linear or nonlinear)
- **Dynamic phase**: $T_\mathrm{w}^\textrm{air}(\epsilon) = T_\mathrm{w}^\textrm{air}_\textrm{static} + k_\mathrm{dyn}(\max\{T_\mathrm{w}^\textrm{air}_\textrm{static}, 0\}) (\epsilon - \epsilon_\textrm{static})$

### Tension force application
The effective tension force vector is applied (opposite signs) to the nodes at each segment end. Each mid-node receives two tension forces, one from each adjacent segment.

### Damping coefficient
$c = \frac{\lambda_\mathrm{a}}{100}\ c_\textrm{crit}$ where $\lambda_\mathrm{a}$ is target tension damping.

> Only included with explicit integration. Implicit integration has built-in numerical damping.

## Cross-References
- [[Linetheory,Structuralmodeldetails.md|Structural model details]] — spring-damper types
- [[Linetheory,Linepressureeffects.md|Line pressure effects]] — internal/external pressure
- [[Linetheory,Calculationstage2bendmoments.md|Stage 2: Bend moments]]
- [[Linetheory,Treatmentofcompression.md|Treatment of compression]]
- [[Linetheory,Calculationstage4torsionmoments.md|Stage 4: Torsion moments]] — twist angle
