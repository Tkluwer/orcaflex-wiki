---
title: "Modal analysis: Theory"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Modalanalysis,Theory.htm"
toc_path: "Modal analysis"
source_hash: "ce685ad17cb6a74f4371ce9c66e8788bb6f94456.html"
topics: [modal analysis, theory, eigenproblem, natural modes, discretisation, normalisation, offset distribution, eigensolvers, seabed friction, vessel added mass, nonlinear stiffness]
entities_referenced: [Line, Vessel]
concepts_referenced: [undamped natural modes, eigenproblem, mass matrix, stiffness matrix, discretisation error, mode shape non-uniqueness, seabed friction modification, fluid loading stiffness, nonlinear stiffness, hysteretic stiffness, vessel added mass, line containment, mode offset distribution, normalisation, modal mass, modal stiffness, Lanczos algorithm, direct eigensolver]
related_pages: ["Modalanalysis,Dataandresults.md"]
last_ingested: "2026-05-05"
---
# Modal analysis: Theory

## Summary
This page provides the full theoretical foundation for OrcaFlex's modal analysis. Starting from the single-degree-of-freedom harmonic oscillator and generalising to discretised multi-degree-of-freedom systems, it derives the eigenproblem formulation. It then covers how OrcaFlex handles real-world complications: seabed friction (modified to be conservative), fluid loading stiffness terms (excluded), nonlinear/hysteretic line type stiffness (tangent stiffness used), vessel added mass (frequency-dependent data excluded; constant matrix recommended), line containment inertia (excluded for performance), and the eigensolver choice (Lanczos vs direct). The mode offset normalisation and distribution calculation are presented in full mathematical detail, along with the modal mass and stiffness definitions.

## Key Content

### Outline Theory
Starting from the single degree of freedom undamped equation of motion:
$$m x''(t) = -k x(t)$$
The solution is simple harmonic: $x(t) = a\sin(\omega t)$, giving the familiar results:
$$\omega = \sqrt{\frac{k}{m}}, \quad T = 2\pi\sqrt{\frac{m}{k}}$$

### Discretisation of Continuous Systems
For a discretised line with $n$ degrees of freedom, the equations become matrix equations. The eigenproblem is:
$$\omega^2 \mat{M} \vec{x} = \mat{K} \vec{x}$$

This has $n$ solutions. The $i$th solution has frequency $\omega = \omega_i$ and amplitude $\vec{x}=\vec{a}_i$: the $i$th natural mode, representing a standing wave oscillation where all degrees of freedom oscillate at frequency $\omega_i$ but with different amplitudes.

The discretised modes are broadly close to the continuous ones and become closer with finer discretisation. For any given discretisation level, accuracy is better for lower modes and progressively worse for higher modes. The highest modes represent oscillations whose wavelengths are of the same order as segment length and are unlikely to be physically realistic.

The eigenvectors $\vec{a}_i$ are only unique up to a scalar multiple: if $\vec{x}=\vec{a}_i$ is a solution, so is $\lambda \vec{a}_i$ for any real $\lambda$. It is the *relative* differences between components that constitute the mode shape.

### Seabed Friction
The theory requires symmetric mass and stiffness matrices, which is not always the case (e.g. friction). Friction is non-conservative, leading to non-symmetric stiffness terms when a node is slipping (deflection from its friction target position exceeds $D_\textrm{crit}$).

For modal analysis, OrcaFlex assumes nodes on the seabed are restrained by a linear stiffness calculated as the product of the seabed's shear stiffness $k_\mathrm{s}$ and the node's contact area $a$. This stiffness corresponds to a linear spring in the plane of the seabed connecting the node and its target position with stiffness $k_\mathrm{s}a$. This modification results in a symmetric, conservative system amenable to modal analysis.

### Stiffness Terms Due to Fluid Loading
Undamped modal analysis excludes damping terms. Fluid loads contribute stiffness terms (from perturbations of position/orientation changing the fluid load vector direction), but these are not included by OrcaFlex in the modal analysis.

### Nonlinear Line Type Stiffness
A fundamental assumption is linearity. For nonlinear elastic stiffness, the local tangent stiffness is used -- adequate for small oscillations. For hysteretic stiffness, the local tangent stiffness is ill-defined (multi-valued, depends on perturbation direction).

- For **hysteretic bending**: if depressurised behaviour is selected, modal analysis uses linear bend stiffness from the slope of the final two rows. For pressurised behaviour, an average of possible stiffness values is used.
- For **externally calculated** axial/bend stiffness: OrcaFlex uses the nominal stiffness value the external function provides, since the interface provides no mechanism for tangent stiffness specification.

In practice, tension often dominates over bend stiffness for lateral stiffness, so inaccuracy from hysteretic/externally calculated bend stiffness may not be significant.

### Vessel Added Mass
In a whole system modal analysis including vessel degrees of freedom, vessel added mass is usually significant. However, if added mass and damping data are frequency dependent, there is no easy way to account for this; added mass is therefore neglected if data are frequency dependent.

To account for added mass, use a **single constant added mass matrix**, which is included in the system-wide mass matrix. You must assess what modes are of interest and choose appropriate added mass values based on their associated frequency. If added mass varies significantly with frequency, perform multiple modal analyses with different matrices.

### Line Contact with Containment
For line contact with containment, the modal analysis excludes most fluid inertia contributions between contained line nodes and the containing line's contents fluid:
- For an outer (containing) line: excludes *all* line containment effects.
- For an inner (contained) line: excludes line containment effects *except for* the external fluid density being that of the containing line's contents.

These effects are excluded because the associated inertia terms introduce inertial couplings between inner and outer lines, which may significantly increase computational cost.

### Mode Offset Distribution
For VIV analysis, modes are classified by offset distribution between inline, transverse, axial, and rotational components.

#### Mode Offset Normalisation
Each node offset vector $\vec{a}_{mn}$ is partitioned into translational ($\vec{a}_{mn}^\mathrm{T}$, in length units) and rotational ($\vec{a}_{mn}^\mathrm{R}$, in radians) parts. The entire mode offset vector is scaled so the largest magnitude over all nodes is $1$.

#### Distribution
The inline, transverse, and axial components of overall translation are calculated as:
$$\begin{aligned}
    M_{m\mathrm{i}} &= \left( \sum_n l_n\, t_{mn\mathrm{i}}^2 \right)^{\small{1/2}} \\
    M_{m\mathrm{t}} &= \left( \sum_n l_n\, t_{mn\mathrm{t}}^2 \right)^{\small{1/2}} \\
    M_{m\mathrm{a}} &= \left( \sum_n l_n\, t_{mn\mathrm{a}}^2 \right)^{\small{1/2}}
\end{aligned}$$
where $l_n$ is the nodal length. The scaling by $l_n$ provides independence from discretisation level.

If torsion is included, a rotational component is added, scaling rotational offsets by the node's radius of gyration $g_n$ for dimensional consistency:
$$M_{m\mathrm{r}} = \left( \sum_n l_n\, (g_n r_{mn\mathrm{i}})^2 \right)^{\small{1/2}} + \left( \sum_n l_n\, (g_n r_{mn\mathrm{t}})^2 \right)^{\small{1/2}} + \left( \sum_n l_n\, (g_n r_{mn\mathrm{a}})^2 \right)^{\small{1/2}}$$

Each component is expressed as a percentage of their sum $M_m = M_{m\mathrm{i}}{+}M_{m\mathrm{t}}{+}M_{m\mathrm{a}}{+}M_{m\mathrm{r}}$ to produce the offset distribution.

### Modal Mass and Stiffness
Modal mass: $m_m = \vec{a}_m^\mathrm{T} \mat{M} \vec{a}_m$ where $\vec{a}_m$ is the normalised mode shape vector and $\mat{M}$ is the mass matrix.

Modal stiffness: $k_m = \omega_m^2 m_m$ which is equivalent to $k_m = \vec{a}_m^\mathrm{T} \mat{K} \vec{a}_m$ where $\mat{K}$ is the stiffness matrix.

### Eigen-solvers
OrcaFlex uses two eigen-solvers based on the number of modes extracted ($m$) and degrees of freedom ($n$):

- If $m\leq n/3$ and $m\leq 1000$: **iterative Lanczos algorithm** (much faster, much less memory for large problems).
- Otherwise: direct method based on tridiagonal matrix diagonalisation.

A subtlety: the Lanczos algorithm finds eigenvalues in order (largest/smallest first). So if you ask for modes 5 to 10, the solver must first find modes 1 to 4, making $m$ effectively 10 in this case.

## Cross-References
- [[Modalanalysis,Dataandresults.md|Modal analysis data and results]] -- user interface, mode classification, VIV export
- Frictiontheory.htm -- friction theory and target position
- Environment,Seabeddata.htm -- seabed shear stiffness
- Linetheory,Interactionwithseabedandshapes.htm -- node contact area
- Linetypes,Structuredata.htm -- axial and bend stiffness, hysteretic bending
- Externalfunctions.htm -- externally calculated stiffness
- Vesseltypes,Stiffness,addedmassanddamping.htm -- vessel added mass and damping
- Linecontact,Modelling.htm -- line contact and containment
- Linedata.htm -- include torsion
