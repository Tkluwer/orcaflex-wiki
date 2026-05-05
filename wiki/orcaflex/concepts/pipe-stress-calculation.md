---
title: "Pipe Stress Calculation"
product: "OrcaFlex"
type: concept
topics: ["line theory", "pipe stress", "stress matrix", "von Mises", "Lamé", "wall tension", "bend moment", "shear force", "torque", "stress loading factors", "stress-CAESAR"]
source_pages:
  - "orcflex/source-summaries/Linetheory,Pipestresscalculation.md"
  - "orcflex/source-summaries/Linetheory,Pipestressmatrix.md"
  - "orcflex/source-summaries/Linetheory,Linepressureeffects.md"
related_entities:
  - "../entities/Line.md"
  - "../entities/LineType.md"
  - "../entities/HomogeneousPipe.md"
related_concepts:
  - "line-structural-model.md"
  - "line-pressure-effects.md"
---
# Pipe Stress Calculation

## What It Is
OrcaFlex computes a full $3{\times}3$ symmetric stress tensor at any point within the cross-section of a simple pipe. The stress calculation starts from six load components -- internal and external pressures, wall tension, curvature/bend moment, shear force, and torque -- and builds the stress matrix using Lamé's thick-walled cylinder equations for pressure-induced stresses, beam theory for axial and bending stresses, and Saint-Venant torsion for shear stresses from torque. From this matrix, von Mises and other derived stress results are extracted.

## Why It Matters
Stress results are often the primary engineering output of a line analysis. They are used for code checks (e.g., API, DNV), fatigue assessment, and ultimate limit state verification. The reported stresses incorporate the combined effects of tension, bending, torsion, shear, and pressure -- all resolved to a specific material point within the pipe wall. Understanding how OrcaFlex builds the stress matrix is critical for interpreting which load component dominates at which location around the circumference, and for knowing the limits of the underlying assumptions (which restrict valid use to simple steel or titanium pipes, not composite flexible structures).

## Where It Applies
The stress calculation applies to [[../entities/Line.md|Line]] objects whose line type is a simple homogeneous pipe (steel, titanium, or any uniform material). It explicitly does **not** apply to composite-structure flexible pipes, where the load-sharing between layers is complex and not captured by a single-cylinder model. Stress results are reported on the line results form and can be used with [[../entities/CodeCheck.md|code check]] analyses and [[../entities/FatigueAnalysis.md|fatigue analysis]].

To use stress results, the following must be specified on the line type form:
- Stress diameters $O\!D_\textrm{stress}$ and $I\!D_\textrm{stress}$ (defaulting to geometric OD and ID)
- Stress loading factors $C_1$ (tensile), $C_2$ (bending), $C_3$ (shear), $C_4$ (torsional)
- For nonlinear stress-strain: the material's stress-strain curve

## How It Works

### Cross-Section Load Components
At each mid-segment cross-section, OrcaFlex calculates six load quantities:

1. Internal pressure $p_\mathrm{i}$ and external pressure $p_\mathrm{o}$
2. Wall tension $T_\mathrm{w}$ (axial, derived from effective tension and pressure)
3. Curvature vector $\vec{c}$ with components $(c_\mathrm{x}, c_\mathrm{y}, 0)$ in the cross-section plane
4. Bend moment vector $\vec{m}$ with components $(m_\mathrm{x}, m_\mathrm{y}, 0)$
5. Shear force vector $\vec{s}$ with components $(s_\mathrm{x}, s_\mathrm{y}, 0)$
6. Torque $\tau$ (axial)

The cross-section frame of reference has origin at the pipe centreline, $z$-axis along the pipe axis (positive toward end B), and $x$- and $y$-axes normal to the pipe axis in the plane of the cross-section.

### Stress Matrix Structure
At any point $\vec{p}$ within the stress annulus, identified by polar coordinates $(r, \theta)$, a local set of axes $(R, C, Z)$ is defined: $R$ radially outward, $C$ circumferentially (positive in direction of increasing $\theta$), and $Z$ along the pipe axis. With respect to these axes, stress is the symmetric $3{\times}3$ matrix:

$$\begin{bmatrix}
\sigma_\textrm{RR} & \sigma_\textrm{RC} & \sigma_\textrm{RZ} \\
\sigma_\textrm{RC} & \sigma_\textrm{CC} & \sigma_\textrm{CZ} \\
\sigma_\textrm{RZ} & \sigma_\textrm{CZ} & \sigma_\textrm{ZZ}
\end{bmatrix}$$

### Diagonal Terms (Normal Stresses)

**Radial stress $\sigma_\textrm{RR}$ and hoop stress $\sigma_\textrm{CC}$** are produced by internal and external pressure, calculated using Lamé's equation for a thick-walled cylinder with diameters $I\!D_\textrm{stress}$ and $O\!D_\textrm{stress}$:

\begin{align}
\sigma_\textrm{RR} &= a - \frac{b}{r_\textrm{wall}^2} \\
\sigma_\textrm{CC} &= a + \frac{b}{r_\textrm{wall}^2}
\end{align}

where the radial coordinate $r_\textrm{wall}$ is clamped to $0.5\,I\!D_\textrm{stress}$ for points inside the bore and to $0.5\,O\!D_\textrm{stress}$ for points outside the stress OD. The constants $a$ and $b$ satisfy the boundary conditions:

\begin{align}
a - \frac{b}{(0.5\,I\!D_\textrm{stress})^2} &= -p_\mathrm{i} \\
a - \frac{b}{(0.5\,O\!D_\textrm{stress})^2} &= -p_\mathrm{o}
\end{align}

If $I\!D_\textrm{stress} = 0$, OrcaFlex assumes external pressure applies throughout, giving $\sigma_\textrm{RR} = \sigma_\textrm{CC} = -p_\mathrm{o}$.

**Axial stress $\sigma_\textrm{ZZ}$ (linear case)** combines a uniform tensile contribution from wall tension with a linearly varying bending contribution:

\begin{equation}
\sigma_\textrm{ZZ} = \frac{T_\mathrm{w}}{a_\textrm{stress}} + \frac{C_2\,r}{I_\mathrm{xy}}(m_\mathrm{x}\sin\theta - m_\mathrm{y}\cos\theta)
\end{equation}

where $a_\textrm{stress} = \frac{\pi}{4}(O\!D_\textrm{stress}^2 - I\!D_\textrm{stress}^2)$ is the stress area, $I_\mathrm{xy} = \frac{\pi}{64}(O\!D_\textrm{stress}^4 - I\!D_\textrm{stress}^4)$ is the second moment of area (equal for both $x$ and $y$ by axisymmetry), and $C_2$ is the bending stress loading factor. $I_\mathrm{z}$, the polar second moment, equals $2I_\mathrm{xy}$.

**Axial stress (nonlinear case)** for [[../entities/HomogeneousPipe.md|homogeneous pipe]] with nonlinear stress-strain cannot be split into tensile and bending components. Instead:

\begin{equation}
\sigma_\textrm{ZZ} = \sigma(\epsilon_\textrm{ZZ})
\end{equation}

where $\epsilon_\textrm{ZZ} = \epsilon_t + r(c_\mathrm{x}\sin\theta + c_\mathrm{y}\cos\theta)$ and $\epsilon_t$ is the direct tensile strain. The function $\sigma(\epsilon_\textrm{ZZ})$ is the user-supplied stress-strain curve.

### Off-Diagonal Terms (Shear Stresses)

The three independent shear stress components are:

\begin{align}
\sigma_\textrm{RC} &= 0 \\[4pt]
\sigma_\textrm{RZ} &= \frac{C_3}{a_\textrm{stress}}(s_\mathrm{x}\cos\theta + s_\mathrm{y}\sin\theta) \\[4pt]
\sigma_\textrm{CZ} &= C_4\frac{\tau\,r}{I_\mathrm{z}} + \frac{C_3}{a_\textrm{stress}}(s_\mathrm{y}\cos\theta - s_\mathrm{x}\sin\theta)
\end{align}

The $C_3$ terms represent shear stress from the shear force, assumed uniformly distributed across the stress area. The $C_4 \tau r / I_\mathrm{z}$ term is the shear stress from torque (Saint-Venant torsion); it is zero if torsion is not included in the model. By convention, $\sigma_\textrm{RC}$ is taken as zero, reflecting the fact that no in-plane shear arises from the enumerated loads for an axisymmetric cross-section.

### von Mises Stress and CAESAR Conventions
From the stress matrix, OrcaFlex derives the von Mises equivalent stress. The von Mises criterion combines all six stress components (three normal, three shear) into a single scalar representing the distortional energy. This is the standard result used in most pipe code checks.

OrcaFlex follows the **stress-CAESAR** sign convention: tensile stresses and stresses that would elongate the pipe are positive. This convention matches the CAESAR II pipe stress analysis software widely used in the offshore industry, ensuring consistency when comparing OrcaFlex results with separate pipe stress analyses.

The stress loading factors ($C_1$ through $C_4$) are provided for detailed stress analysis. When set to their default values of 1, the stress components are computed directly from the forces and moments. Non-default values can be used to apply stress concentration or intensification factors consistent with piping codes (e.g., $C_2$ for bend stress intensification at mitre bends or flanges). Note that if homogeneous pipe additional bending stiffness is in use, the stress loading factors must all be 1, as the load partitioning between original and additional stiffness is handled automatically.

## Key Parameters & Tradeoffs
| Parameter | Effect | Guidance |
|-----------|--------|----------|
| $O\!D_\textrm{stress}$, $I\!D_\textrm{stress}$ | Define the stress-bearing annulus | Default to geometric diameters; reduce to exclude coatings, liners, or buoyancy from stress |
| $C_1$ (tensile) | Scales axial tensile stress component | Use 1.0 normally; increase for stress concentration at threaded connections |
| $C_2$ (bending) | Scales bending stress | Use >1 for bend stress intensification factors per piping codes |
| $C_3$ (shear) | Scales shear stress from shear force | Usually 1.0; shear stress is typically small in slender pipes |
| $C_4$ (torsional) | Scales shear stress from torque | Use 1.0 normally; adjust for torsional stress concentrations |
| Nonlinear stress-strain | Replaces linear $\sigma_\textrm{ZZ}$ with direct material curve | Essential for high-strain scenarios beyond yield; available only for homogeneous pipe |

## Limitations & Assumptions
- **Simple pipe only.** The stress calculation assumes a single uniform cylinder carries all loads. It is not valid for composite flexible pipes (unbonded layers, interlocked carcass, pressure armour) where load-sharing between layers is complex and material-specific.
- **Stress diameters separate from geometric diameters.** If $I\!D_\textrm{stress}$ and $O\!D_\textrm{stress}$ differ from the geometric ID and OD, OrcaFlex assumes material between the geometric and stress diameters is transparent to pressure. This may not hold for bonded coatings or structural liners.
- **Shear stress distribution is approximate.** Shear force is assumed uniformly distributed across the stress area, whereas beam theory predicts a parabolic distribution. For slender pipes (length $>$ diameter), shear stresses are small compared to bending stresses, so this approximation is generally acceptable.
- **No local buckling.** OrcaFlex computes the stress state but does not check it against buckling criteria. Local wall buckling assessment requires post-processing with separate tools using OrcaFlex's reported stresses or wall tension.
- **No thermal stress.** The stress calculation does not include thermal expansion effects directly; these must be modelled through the expansion factor and pre-strain settings on the line type.
- **Homogeneous pipe additional stiffness.** When additional bending stiffness is active, stress loading factors must remain at 1; the load partitioning between structural and hydrodynamic bending stiffness is handled internally.

## Related
- [[../entities/Line.md]] -- the Line object for which stress is calculated
- [[../entities/LineType.md]] -- where stress diameters and loading factors are specified
- [[../entities/HomogeneousPipe.md]] -- homogeneous pipe category, required for nonlinear stress-strain
- [[line-structural-model.md]] -- the five-stage structural calculation that produces the forces and moments
- [[line-pressure-effects.md]] -- how effective/wall tension and pressures are determined
- [[../entities/CodeCheck.md]] -- code check analysis that uses stress results
- [[../entities/FatigueAnalysis.md]] -- fatigue analysis that uses stress range results
