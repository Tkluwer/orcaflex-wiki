---
title: "Line theory: Calculation stage 2 bend moments"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linetheory,Calculationstage2bendmoments.htm"
toc_path: "Theory|Line theory"
source_hash: "d868b1def8b15bf5798432f0264dc1d14ae2fa6b.html"
topics: ["theory", "line", "bending", "curvature", "bend-moment", "hysteretic-bending"]
entities_referenced: ["Line"]
concepts_referenced: ["bending-stiffness", "curvature", "hysteretic-bending", "isotropic-bending", "non-isotropic-bending"]
related_pages: ["orcflex/source-summaries/Linetheory,Structuralmodeldetails.md", "orcflex/source-summaries/Linetheory,Calculationstage1tensionforces.md", "orcflex/source-summaries/Linetheory,Calculationstage3shearforces.md"]
last_ingested: "2026-05-05"
---
# Line theory: Calculation stage 2 bend moments

## Summary
Stage 2 calculates bend moments at each node from the bending spring-dampers spanning the angle between the node's axial direction and each adjacent segment's axial direction. Covers linear isotropic, linear non-isotropic, and nonlinear isotropic bending with choice between elastic and hysteretic models.

## Key Content

### Curvature calculation
Each node has bending spring-dampers at either side, spanning angle $\alpha$ between the node axial direction $\vec{n}_\mathrm{z}$ and the segment axial direction $\vec{s}_\mathrm{z}$.

- Node frame $\mathbf{N}_\mathrm{xyz}$: $\vec{n}_\mathrm{z}$ axial, $\vec{n}_\mathrm{x}$ and $\vec{n}_\mathrm{y}$ normal to line axis (determined by gamma angle)
- Segment frames $\mathbf{S}_\mathrm{x_1y_1z}$ (end A side) and $\mathbf{S}_\mathrm{x_2y_2z}$ (other end)

Effective curvature vector $\vec{c}$: direction = binormal (orthogonal to both $\vec{s}_\mathrm{z}$ and $\vec{n}_\mathrm{z}$), magnitude = $\alpha_2/(0.5\ l_0)$.

### Linear, isotropic bending stiffness

Bend moment $\vec{m}_2$ in binormal direction $\vec{b}_2 = \text{unit}(\vec{s}_\mathrm{z} \times \vec{n}_\mathrm{z})$:
\begin{equation}
\lvert \vec{m}_2 \rvert = EI\ |c| + d\ \dot{|c|}
\end{equation}

Where:
- $EI=$ bending stiffness
- $d = \frac{\lambda_\mathrm{b}}{100}\ d_\textrm{crit}$, $d_\textrm{crit} = l_0 \sqrt{m\ EI\ l_0}$
- $\lambda_\mathrm{b}=$ target bending damping
- $m=$ segment mass (including contents, excluding attachments)

> Damping only included with explicit integration.

### Linear, non-isotropic bending stiffness
\begin{equation}
\begin{aligned}
\text{$m_2$ component in $S_\mathrm{x_2}$ direction} &= EI_x\ c_x + d_x \dot{c_x} \\
\text{$m_2$ component in $S_\mathrm{y_2}$ direction} &= EI_y\ c_y + d_y \dot{c_y}
\end{aligned}
\end{equation}

### Nonlinear, isotropic bending stiffness
\begin{equation}
\lvert \vec{m}_2 \rvert = BM(|c|) + d'\ \dot{|c|}
\end{equation}

$BM(|c|)$ from tabular variable data or nonlinear stress-strain relationship for homogeneous pipe. $EI_\textrm{nom}$ is bending stiffness at zero curvature.

> **Warning:** OrcaFlex does NOT permit combined nonlinear AND non-isotropic bending stiffness.

### Elastic vs hysteretic model

**Non-hysteretic (elastic):** Bend moment follows the same nonlinear moment-curvature path in both directions (symmetric).

**Hysteretic:** Bend moment path depends on curvature history. Curvature increments are undone on a *first in first out* basis (vs symmetric *last in first out*). Results in classic hysteresis loops.

> **Warning:** Hysteretic model is not suitable for rate-dependent effects. Intended for hysteresis from yield or slippage in composite line structures.

### Application
Two bend moments per node (one from each adjacent segment's spring-damper).

## Cross-References
- [[Linetheory,Structuralmodeldetails.md|Structural model details]] — bending spring-dampers
- [[Linetheory,Calculationstage1tensionforces.md|Stage 1: Tension forces]]
- [[Linetheory,Calculationstage3shearforces.md|Stage 3: Shear forces]]
