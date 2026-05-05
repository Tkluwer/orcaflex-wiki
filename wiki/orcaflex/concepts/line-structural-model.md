---
title: "Line Structural Model"
product: "OrcaFlex"
type: concept
topics: ["line theory", "finite element model", "nodes", "segments", "spring-dampers", "tension", "bending", "torsion", "shear", "compression", "Euler strut"]
source_pages:
  - "orcflex/source-summaries/Linetheory,Overview.md"
  - "orcflex/source-summaries/Linetheory,Structuralmodeldetails.md"
  - "orcflex/source-summaries/Linetheory,Calculationstage1tensionforces.md"
  - "orcflex/source-summaries/Linetheory,Calculationstage2bendmoments.md"
  - "orcflex/source-summaries/Linetheory,Calculationstage3shearforces.md"
  - "orcflex/source-summaries/Linetheory,Calculationstage4torsionmoments.md"
  - "orcflex/source-summaries/Linetheory,Calculationstage5totalload.md"
  - "orcflex/source-summaries/Linetheory,Treatmentofcompression.md"
related_entities:
  - "../entities/Line.md"
  - "../entities/LineType.md"
related_concepts:
  - "line-pressure-effects.md"
  - "line-end-conditions.md"
  - "pipe-stress-calculation.md"
---
# Line Structural Model

## What It Is
OrcaFlex represents a line as a lumped-mass finite element model. The line is divided into a series of straight, massless *model segments* with a *node* at each end. Nodes and segments are numbered 1, 2, 3, ... sequentially from end A to end B, so segment $n$ joins nodes $n$ and $n{+}1$. The segments model only the axial and torsional structural properties of the line; all other properties -- mass, weight, buoyancy, drag, added mass -- are lumped to the nodes. This arrangement decouples inertia from the structural spring-damper network, making the numerical formulation efficient for time-domain simulation of slender marine structures.

Each node is effectively a short straight rod representing the two half-segments on either side of it (or, for an end node, just the one half-segment next to it). Each line segment is conceptually split in half, and the distributed properties of each half-segment are concentrated at the corresponding node. The only exception is that weight can be applied at an offset from the node centre.

## Why It Matters
The lumped-mass FE approach is the foundation for every force and stress result OrcaFlex produces for lines. Understanding which forces go where -- tension in segments, bending at the segment-node interfaces, torsion in segments, and all external loads at nodes -- is essential for interpreting results and diagnosing convergence problems. Incorrect segmentation (too few nodes, or too coarse near regions of high curvature) leads directly to unreliable bending and stress predictions, particularly where compression loads are significant.

## Where It Applies
This model applies to every line type in OrcaFlex: risers, mooring lines, umbilicals, hoses, pipelines, and cables. All [[../entities/Line.md|Line]] objects, regardless of whether they represent steel pipe, chain, rope, or composite structures, use this same underlying FE framework. The differences between line types manifest in the stiffness properties assigned to the spring-dampers and the mass/buoyancy properties lumped to the nodes.

## How It Works

### Segment Spring-Dampers
Three types of spring-dampers constitute the structural model:

1. **Axial spring-damper** -- at the centre of each segment. Applies equal and opposite effective tension forces to the nodes at each end.
2. **Rotational bending spring-dampers** -- either side of a node, spanning the angle between the node's axial direction $\vec{n}_\mathrm{z}$ and the segment's axial direction $\vec{s}_\mathrm{z}$. The line need not have axial symmetry: different bending stiffness values can be set for two orthogonal planes of bending.
3. **Torsional spring-damper** -- at the centre of each segment (present only if torsion is included in the model). Applies equal and opposite torque moments to the segment's end nodes. If torsion is not included, the two segment halves are free to twist relative to each other.

### Five-Stage Calculation
OrcaFlex computes structural forces and moments on each mid-line node through five sequential stages. This decomposition allows each force type to be calculated independently before summation:

**Stage 1 -- Tension forces.** The effective tension in each segment is computed from the axial spring-damper. The wall tension $T_\mathrm{w}$ is determined from the axial stiffness properties, and converted to effective tension using:

$$T_\mathrm{e} = T_\mathrm{w} + (p_\mathrm{o}a_\mathrm{o} - p_\mathrm{i}a_\mathrm{i})$$

For linear axial stiffness, wall tension includes contributions from axial strain, the Poisson ratio effect, tension/torque coupling (when torsion is included), and numerical damping:

$$T_\mathrm{w} = EA\ \epsilon - 2\nu(p_\mathrm{o}a_\mathrm{o} - p_\mathrm{i}a_\mathrm{i}) + k_\mathrm{tt}\frac{\tau}{l_0} + EA\ c\ \dot{l}\frac{1}{l_0}$$

where $\epsilon = (l-\lambda l_0)/(\lambda l_0)$ is the total mean axial strain, $\lambda$ is the expansion factor, $l_0$ is the unstretched length, and $\nu$ is the Poisson ratio. Nonlinear and static-dynamic stiffness formulations are also supported.

**Stage 2 -- Bend moments.** Each node has bending spring-dampers on both sides, spanning angle $\alpha$ between the node axial direction $\vec{n}_\mathrm{z}$ and the adjacent segment's axial direction $\vec{s}_\mathrm{z}$. The effective curvature vector $\vec{c}$ has direction along the binormal (orthogonal to both $\vec{s}_\mathrm{z}$ and $\vec{n}_\mathrm{z}$) and magnitude $\alpha/(0.5\,l_0)$. For linear isotropic bending:

$$\lvert\vec{m}_2\rvert = EI\,|c| + d\,\dot{|c|}$$

where $d = \frac{\lambda_\mathrm{b}}{100}d_\textrm{crit}$ and $d_\textrm{crit} = l_0\sqrt{m\,EI\,l_0}$. Non-isotropic bending allows separate stiffness values $EI_x$ and $EI_y$ for two orthogonal planes. A nonlinear moment-curvature relationship can also be specified, supporting either elastic (non-hysteretic) or hysteretic behaviour -- the latter producing classic hysteresis loops with curvature increments undone on a first-in-first-out basis.

**Stage 3 -- Shear forces.** Each segment is treated as a straight stiff rod with bend moment varying linearly from $\vec{m}_1$ (end nearest A) to $\vec{m}_2$ (other end). The shear force is the rate of change of this linear moment variation:

$$\vec{f}_\mathrm{s} = \vec{s}_\mathrm{z} \times \frac{1}{l}(\vec{m}_2 - \vec{m}_1)$$

This vector formula defines both the magnitude and direction of the shear force.

**Stage 4 -- Torsion moments.** If torsion is included, the segment end orientations $\vec{s}_\mathrm{x_1},\vec{s}_\mathrm{y_1}$ and $\vec{s}_\mathrm{x_2},\vec{s}_\mathrm{y_2}$ are found by rotating the adjacent node frames through the bend angle about the binormal -- a twist-free rotation. The twist angle $\tau$ is the difference between these two end orientations. For linear torsional stiffness:

$$\lvert\vec{m}\rvert = k\frac{\tau}{l_0} + k_\mathrm{tt}\,\epsilon + c\,\dot{\tau}$$

where $k$ is the torsional stiffness and $I_\mathrm{z}$ (used in the critical damping) is the rotational moment of inertia about the segment axis from structural mass only -- contents do not twist with the pipe.

**Stage 5 -- Total load.** All structural loads from the preceding stages (two per adjacent segment) are summed with non-structural loads -- weight, hydrodynamic and aerodynamic drag, added mass, lift, slam forces, and any other external forces -- to give the total force and total moment on each node.

### Treatment of Compression
A segment experiences compression when its effective tension becomes negative. OrcaFlex provides two modes governed by the *compression is limited* setting:

- **Compression is limited: No** -- The segment behaves as a strut supporting unlimited elastic compression. This is appropriate when bending stiffness is significant.
- **Compression is limited: Yes** -- The segment is modelled as an elastic Euler strut, with compression capped at the segment Euler load $\pi^2 EI / l_0^2$. This correctly represents chain or very flexible rope that supports little or no compression (for chain with zero bending stiffness, the Euler load limit is zero).

The segment Euler load also serves as a diagnostic check: if compression in any segment exceeds its Euler load, the deformation wavelength is shorter than the segmentation can represent, and the results may be unreliable. Such segments are flagged with infringement warnings, and the model should be re-run with shorter segments in the affected region.

## Key Parameters & Tradeoffs
| Parameter | Effect | Tradeoff |
|-----------|--------|----------|
| Number of segments | Governs spatial resolution | More segments = more accurate curvature, but longer runtime |
| Segment length distribution | Controls local accuracy near bends/terminations | Short segments near ends resolve bend stiffener curvature; uniform elsewhere |
| Axial stiffness $EA$ | Governs tension response to stretch | High $EA$ = stiff axial response, potential for ill-conditioning with explicit integration |
| Bending stiffness $EI$ | Governs curvature response | Low $EI$ + long segments = Euler load violations under compression |
| Torsional stiffness $k$ | Governs twist response | Only active when torsion is included; couples with tension via $k_\mathrm{tt}$ |
| Target damping $\lambda_\mathrm{a},\lambda_\mathrm{b},\lambda_\mathrm{t}$ | Numerical damping for explicit integration | Too high = non-physical energy dissipation; only applies with explicit integration |
| Compression is limited | Euler strut cap or unlimited compression | Unlimited = better for pipe; limited = correct for chain/rope |

## Limitations & Assumptions
- The model assumes small strains and linear-elastic structural response (unless nonlinear bending/torsion or stress-strain is explicitly specified).
- Bending spring-dampers assume the angle between node and segment directions is small enough that curvature can be approximated as $\alpha/(0.5\,l_0)$. Very large angular deviations between adjacent segments indicate inadequate segmentation.
- The five-stage calculation is sequential, not coupled: shear forces are computed from previously-calculated bend moments, not simultaneously. This is valid for slender beams where shear deformation is negligible.
- Torsion coupling to tension ($k_\mathrm{tt}$) is a linear approximation; physically, coupling can be nonlinear for some pipe constructions.
- Compression treatment via Euler strut assumes buckling occurs in the fundamental mode; higher buckling modes require explicit modelling with finer segmentation.
- Numerical damping terms are only included with explicit integration; implicit integration provides its own numerical damping.

## Related
- [[../entities/Line.md]] -- the Line object this structural model represents
- [[line-pressure-effects.md]] -- how pressure contributes to effective tension vs wall tension
- [[line-end-conditions.md]] -- how end connections interact with the structural model
- [[pipe-stress-calculation.md]] -- how the structural loads feed into pipe stress results
