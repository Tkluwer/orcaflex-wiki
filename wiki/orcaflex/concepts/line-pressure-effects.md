---
title: "Line Pressure Effects"
product: "OrcaFlex"
type: concept
topics: ["line theory", "tension", "pressure", "effective tension", "wall tension", "internal pressure", "external pressure", "stress annulus", "pipe buckling"]
source_pages:
  - "orcflex/source-summaries/Linetheory,Linepressureeffects.md"
  - "orcflex/source-summaries/Linetheory,Calculationstage1tensionforces.md"
  - "orcflex/source-summaries/Linetheory,Pipestresscalculation.md"
related_entities:
  - "../entities/Line.md"
  - "../entities/LineType.md"
related_concepts:
  - "line-structural-model.md"
  - "pipe-stress-calculation.md"
---
# Line Pressure Effects

## What It Is
OrcaFlex distinguishes between two types of tension in a line: *effective tension* ($T_\mathrm{e}$) and *wall tension* ($T_\mathrm{w}$). Effective tension is the tension that the FE model works with -- it is the force transmitted by the axial spring-damper and governs the global structural behaviour including Euler buckling. Wall tension is the physical axial force carried by the pipe wall material itself -- it is what matters for local stress calculations and pipe wall buckling. The two are related by the internal and external fluid pressures acting on the pipe's stress annulus areas.

## Why It Matters
Confusing effective tension with wall tension leads to serious errors. A line under high external pressure can have a large positive wall tension while its effective tension is negative, meaning it is in effective compression and at risk of Euler buckling. Conversely, high internal pressure can produce a positive effective tension while the wall is in compression -- a dangerous condition for local wall buckling. Understanding the distinction is essential for correct structural assessment of all pressurized marine lines. The wall tension formula is also the gateway to pipe stress calculation, since OrcaFlex's stress matrix uses wall tension (not effective tension) as its axial load input.

## Where It Applies
Pressure effects apply to every [[../entities/Line.md|Line]] object that contains internal fluid and is submerged. The concepts are relevant whenever:
- Internal contents pressure is specified on the line data form
- The line passes through varying external pressure (depth-dependent)
- Stress results are needed (they require correct wall tension)
- Pipe buckling is a design concern (both Euler and local buckling checks)
- The line has attached buoyancy or structural linings (with important caveats -- see Limitations)

## How It Works

### The Fundamental Relationship
Effective tension and wall tension are related by:

\begin{equation}
T_\mathrm{w} = T_\mathrm{e} + (p_\mathrm{i}a_\mathrm{i} - p_\mathrm{o}a_\mathrm{o})
\end{equation}

This equation is the force balance at a cross-section through the pipe, accounting for the end-cap effect of internal and external pressures. The physical picture: imagine a segment of pipe with end caps. The wall must carry the effective tension (the net axial force transmitted to adjacent structure) *plus* the force from internal pressure pushing outward on the end caps *minus* the force from external pressure pushing inward on the end caps.

### Pressure Definitions
$p_\mathrm{i}$ -- internal pressure, calculated from the contents pressure specified on the line data form, plus the static pressure head due to the instantaneous height difference between the point in question and the reference Z level for contents pressure.

$p_\mathrm{o}$ -- external (surrounding fluid) pressure. This is assumed to be zero at and above the mean water level; below that level it is calculated from the static pressure head due to the instantaneous height difference between the point and the mean water level.

### Stress Annulus Areas
$a_\mathrm{i}$ -- internal cross-section area of the stress annulus: $a_\mathrm{i} = \frac{\pi}{4} I\!D_\textrm{stress}^2$

$a_\mathrm{o}$ -- external cross-section area of the stress annulus: $a_\mathrm{o} = \frac{\pi}{4} O\!D_\textrm{stress}^2$

The areas are calculated using *stress diameters* ($I\!D_\textrm{stress}$, $O\!D_\textrm{stress}$), not the geometric diameters of the line type. This is equivalent to assuming that any annulus between the stress OD and the line type OD carries an axial load matching the ambient external pressure, and any annulus between the stress ID and the line type ID carries an axial load matching the ambient internal pressure. In the default case where stress diameters equal geometric diameters, the stress annulus is simply the full pipe wall cross-section.

### Pressure Effects on Bending
The Poisson ratio effect appears in the wall tension calculation as a pressure-dependent term:

$$T_\mathrm{w} = EA\ \epsilon - 2\nu(p_\mathrm{o}a_\mathrm{o} - p_\mathrm{i}a_\mathrm{i}) + \ldots$$

This means that even without axial strain, pressure alone can induce wall tension through the Poisson coupling between circumferential expansion/contraction and axial contraction/expansion.

### Buoyancy and Pressure Forces
Pressure also generates buoyancy forces lumped to the nodes. Where a segment pierces the sea surface, all fluid-related forces -- including buoyancy, added mass, and drag -- are calculated allowing for the varying wetted length up to the instantaneous water surface level. The external pressure $p_\mathrm{o}$ is zero at and above the mean water level, so surface-piercing lines experience a discontinuity in pressure-derived forces at the waterline.

### Buckling Relevance
Both tension types are relevant to buckling:
- **Euler buckling** (global strut buckling) is governed by *effective tension*. When $T_\mathrm{e}$ is negative, the strut is in effective compression and Euler buckling is possible. The segment Euler load limit $\pi^2 EI / l_0^2$ is applied to effective tension when compression is limited.
- **Local wall buckling** is governed by *wall tension*. OrcaFlex does not model local buckling directly -- it depends critically on detailed pipe construction -- but OrcaFlex reports wall tension so users can perform their own checks.

## Key Parameters & Tradeoffs
| Parameter | Effect | Guidance |
|-----------|--------|----------|
| Contents pressure | Raises $p_\mathrm{i}$; increases $T_\mathrm{e}$ relative to $T_\mathrm{w}$ | Set at the reference Z level; pressure varies with depth from there |
| Reference Z level | Datum for internal pressure head calculation | Normally set to the mean water level or a specified pressure datum |
| Stress ID / OD | Control $a_\mathrm{i}$ and $a_\mathrm{o}$ | Default to geometric ID/OD; reduce to exclude non-structural layers from stress |
| External pressure model | $p_\mathrm{o}$ assumed zero above MWL, hydrostatic below | Appropriate for most offshore scenarios; check for enclosed structures |
| Poisson ratio $\nu$ | Couples pressure to wall tension | Typical steel: ~0.3; affects tension sharing between pressure and axial strain |

## Limitations & Assumptions
- The model assumes that the annulus between stress OD and line type OD carries axial load equal to external pressure, and likewise the annulus between stress ID and line type ID carries axial load equal to internal pressure. This is reasonable for many attached buoyancy and non-structural lining configurations but **may not be suitable for bonded buoyancy or structural linings**. Users must verify suitability and perform separate wall tension/stress calculations if it is not.
- OrcaFlex does not model local buckling of the pipe wall. Wall tension is reported as a result but local buckling assessment requires separate calculations based on pipe construction details.
- External pressure is modelled simply as zero at/above mean water level and hydrostatic below. This ignores wave-induced dynamic pressure fluctuations at the free surface and any effects of trapped air or enclosed annuli.
- If $I\!D_\textrm{stress} = 0$, OrcaFlex assumes external pressure applies throughout the structure, i.e. $\sigma_\textrm{RR} = \sigma_\textrm{CC} = -p_\mathrm{o}$. This is appropriate for a solid rod but may not represent certain pipe-in-pipe configurations.

## Related
- [[../entities/Line.md]] -- the Line object to which pressure effects apply
- [[line-structural-model.md]] -- how effective tension fits into the 5-stage structural calculation
- [[pipe-stress-calculation.md]] -- how wall tension feeds into the stress matrix
