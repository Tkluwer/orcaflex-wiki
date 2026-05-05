---
title: "Seabed Modeling"
product: "OrcaFlex"
type: concept
topics: [seabed modeling, flat seabed, profiled seabed, 3D seabed, elastic seabed model, nonlinear soil model, seabed stiffness, seabed damping, soil shear strength, trench effects]
source_pages:
  [
    "Seabedtheory.md",
    "Seabednonlinearsoilmodeltheory.md",
    "Environment,Seabeddata.md",
    "Linedata,Seabed.md",
    "Linetheory,Interactionwithseabedandshapes.md",
    "Waves,Seabedeffects.md",
  ]
related_entities:
  [
    "../entities/Environment.md",
    "../entities/Line.md",
    "../entities/3DBuoy.md",
    "../entities/6DBuoy.md",
  ]
related_concepts:
  [
    "wave-theory.md",
    "current-modeling.md",
  ]
---
# Seabed Modeling

## What It Is

Seabed modeling in OrcaFlex encompasses two distinct but connected aspects: the **geometric definition** of the seabed surface and the **mechanical model** of how objects interact with it. The seabed surface can be flat (horizontal or sloping), profiled (a 2D curve extruded horizontally), or fully 3D (a triangulated surface with cubic or linear interpolation). The mechanical model determines the reaction forces when objects penetrate the seabed -- either a simple elastic spring model or a sophisticated nonlinear soil model that captures hysteretic behaviour including suction effects.

Objects that interact with the seabed are: **lines** (when a line node penetrates, based on the outer contact diameter), **3D buoys** (when the buoy origin penetrates), **6D buoys** (when any vertex penetrates, each vertex behaving like an independent landing pad), and **drag chains** (treated separately). Other objects are unaffected by the seabed.

## Why It Matters

Seabed interaction defines the boundary condition at the bottom of the water column. For catenary mooring lines and steel catenary risers, the touchdown zone where the line meets the seabed is often the most fatigue-sensitive region. The seabed model controls penetration resistance, friction that restricts lateral movement, and suction that can hold a line down during uplift. Getting the seabed stiffness and friction wrong leads to incorrect line tensions, touchdown point prediction, and fatigue damage estimates. In deep water, where seabed soils are typically very soft (undrained shear strengths of only a few kPa), the nonlinear soil model with hysteretic behaviour is essential for realistic touchdown zone modelling.

## Where It Applies

Seabed interaction affects static analysis (determining equilibrium lay-down of lines), time domain dynamic analysis (touchdown zone cycling, friction damping), and the nominal depth used by wave and current theory. The seabed shape also influences current vertical stretching.

## How It Works

### Seabed Geometry

**Flat seabed**: A plane passing through the seabed origin, inclined by a slope angle in the seabed direction. Only applicable to small slopes (up to 45 degrees, increasingly unrealistic beyond that since bottom current remains horizontal).

**Profile seabed**: A 2D profile defined by a table of (distance from origin, $Z$ coordinate or depth) pairs, with a choice of interpolation method (linear, cubic spline, etc.). The seabed is horizontal normal to the profile direction and beyond the table ends. **Warning:** Linear interpolation can cause difficulties with static convergence and simulation stability -- smoother interpolation methods are recommended. Overshoot in the interpolated profile should be checked with the view profile graph and corrected by adding more points.

**3D seabed**: The most general shape, defined by a set of $(x,y,Z)$ or $(x,y,\text{depth})$ coordinates in a local frame aligned with the seabed direction. OrcaFlex forms a **triangulation** and interpolates with either linear or cubic polynomial methods. Cubic polynomial is recommended for most cases -- it provides smooth interpolation that makes static and dynamic calculations more stable. Linear interpolation is retained for the special case of defining a seabed as multiple flat sloping facets. The **minimum edge triangulation angle** $\alpha$ controls edge artefact removal (set to zero unless artefacts appear at concave edges). Data can be internal or in an external text file.

**Critical note for 3D seabeds:** The seabed only extends as far as the data. Outside the horizontal area specified, the sea is considered infinitely deep. Data must cover the entire area that any model object might contact.

The **nominal depth** is the water depth used for wave theory calculations and current vertical stretching. It defaults to the depth at the seabed origin but can be set independently. For non-horizontal seabeds, choose the nominal depth appropriate for the most wave-sensitive part of the model.

### Elastic Seabed Model

The simpler of the two mechanical models. The seabed behaves as an elastic spring-damper system.

**Normal direction**: The stiffness reaction force is

\begin{equation}
    \vec{f}_\mathrm{R} = r(d)\ a\ \vec{n}
\end{equation}

where $d$ is penetration depth, $r(d)$ is the reaction force per unit contact area, $a$ is the contact area, and $\vec{n}$ is the outward seabed normal. For **linear stiffness**, $r(d) = k_\mathrm{n}d$ where $k_\mathrm{n}$ is the normal seabed stiffness (force per unit area per unit penetration). For **nonlinear stiffness**, $r(d)$ is defined by a variable data table.

**Normal damping** (explicit integration only): Applied only when the object is travelling into the seabed (not when coming out -- no suction). Given by:

\begin{equation}
    \vec{f}_\mathrm{Dn} =
        \begin{cases}
            2 \lambda (m\ k_\textrm{nom} a)^{1/2}\ v_\textrm{n} \vec{n} & \text{for $v_\mathrm{n}>0$} \\
            0 & \text{for $v_\mathrm{n}\leq0$}
        \end{cases}
\end{equation}

where $\lambda$ is the percent critical damping divided by 100, $m$ is the mass of the object, $k_\textrm{nom}$ is the nominal normal stiffness, and $v_\mathrm{n}$ is the normal velocity component (positive into the seabed).

**Tangential damping** (explicit integration only): Opposes tangential velocity:

\begin{equation}
    \vec{f}_\mathrm{Dt} = -2 \lambda (m\ k_\mathrm{t} a)^{1/2}\ v_\mathrm{t} \vec{t}
\end{equation}

where $k_\mathrm{t}$ is the seabed shear stiffness and $v_\mathrm{t}$ is the tangential velocity component. Shear stiffness defaults to the normal stiffness value (at zero penetration for nonlinear stiffness) or can be set independently. Setting shear stiffness to zero disables friction.

**Friction**: Modelled using Coulomb friction (or decoupled lateral/axial friction) with friction coefficients from line type data or seabed section overrides. Seabed tangential resistance profiles allow specification of mobilisation curves (normalised resistance vs. displacement) for a more detailed friction model, including unloading stiffness.

### Nonlinear Soil Model

Developed in collaboration with Prof. Mark Randolph (University of Western Australia), documented in Randolph and Quiggin (2009). Designed for **soft clays and silty clays**, particularly deep water seabeds where mudline undrained shear strength is only a few kPa or less and plastic penetration dominates over elastic response. **Not suitable for caprock**; using it for sand requires very careful parameter selection.

The model uses **four penetration modes**:
1. **Not in contact** -- zero resistance
2. **Initial penetration** -- resistance rises hyperbolically from zero, asymptotically approaching the ultimate penetration resistance
3. **Uplift** -- resistance drops from its starting value, asymptotically approaching the ultimate suction resistance (negative, i.e., holding the object down)
4. **Repenetration** -- resistance rises from its starting value, asymptotically returning toward the ultimate penetration resistance

**Ultimate resistance limits**:

\begin{align*}
    \Pu(z)    &= N_\mathrm{c}(z/D)\ s_\mathrm{u}(z)\ D  \\
    \Pusuc(z) &= -f_\textrm{suc}\ \Pu(z)
\end{align*}

where $s_\mathrm{u}(z) = s_\mathrm{u0} + \rho z$ is the undrained shear strength at penetration $z$ (defined by the shear strength at mudline $s_\mathrm{u0}$ and gradient $\rho$), $D$ is the penetrator contact diameter, $N_\mathrm{c}(z/D)$ is the bearing factor (modelled by a power law for $z/D \ge 0.1$, and a square root approximation for shallower penetration), and $f_\textrm{suc}$ is the suction resistance ratio.

**Hyperbolic formulation**: In each active mode, the resistance $P(z)$ is modelled using a term of hyperbolic form, e.g., for initial penetration:

\begin{equation}
    P(z) = \frac{\zeta}{1+\zeta}\ \Pu(z)
\end{equation}

where $\zeta = \frac{z}{D/K_\textrm{max}}$ is the non-dimensionalised penetration. This provides high stiffness for small reversals while asymptotically approaching the ultimate limit. $K_\textrm{max}$ is the normalised maximum stiffness parameter controlling the reference penetration scale.

**Suction decay**: During large uplift, suction cannot be sustained indefinitely. The model limits suction using an exponential decay factor $\EULz$ that depends on the normalised suction decay distance $\lambda_\textrm{suc}$.

**Repenetration resistance reduction**: After large uplift, repenetration resistance is reduced until the previous maximum penetration is approached. Controlled by the repenetration offset parameter $\lambda_\textrm{rep}$.

**Soil extra buoyancy**: An additional upward force accounts for the fact that penetrating objects displace soil denser than water:

\begin{equation*}
    b = f_\mathrm{b}\ V_\textrm{disp}(\rho_\textrm{soil}-\rho_\textrm{sea})\ g
\end{equation*}

where $f_\mathrm{b} \gt 1$ (normally) accounts for local soil heave around the penetrator.

### Per-Line Seabed Section Control

Individual lines can override global seabed properties on a per-arc-length basis through **seabed sections**. Each section can specify its own normal stiffness, lateral and axial stiffness, damping, and friction coefficients. This enables modelling of:
- Different soil conditions along a pipeline route
- Trench effects through the **covered sections** feature (buried lines with defined cover height)
- Upheaval buckling resistance with cover height models

However, the nonlinear soil model cannot be specified per-section -- only elastic stiffnesses are permitted in seabed sections. If an elastic stiffness is defined in a section, the nonlinear soil model is not used for nodes within that section.

For lines including torsion, the **apply contact forces at centreline** option controls whether friction generates twisting moments about the line axis.

## Key Parameters & Tradeoffs

| Parameter | Effect | Guidance |
|-----------|--------|----------|
| Seabed shape type | Controls geometric complexity | Flat for simple cases; 3D with cubic interpolation for general bathymetry |
| Seabed model | Controls mechanical fidelity | Elastic for simple studies; nonlinear soil model for deep water soft clay touchdown zones |
| Normal stiffness $k_\mathrm{n}$ | Resistance to penetration | Higher values give stiffer seabed; typical soft clay values are much lower than default |
| Shear stiffness $k_\mathrm{t}$ | Controls friction mobilisation distance | Zero disables friction; ~ uses normal stiffness value |
| Percent critical damping $\lambda$ | Controls energy dissipation at seabed | Only active with explicit integration; zero with implicit |
| Suction resistance ratio $f_\textrm{suc}$ | Controls uplift holding force | Lower = less suction; higher = more |
| Normalised maximum stiffness $K_\textrm{max}$ | Controls initial stiffness and approach to ultimate limit | Higher = stiffer, faster approach to limit |
| Suction decay distance $\lambda_\textrm{suc}$ | Controls how quickly suction decays with uplift | Lower = faster decay; higher = suction persists longer |
| Interpolation method (profile/3D) | Affects numerical stability | Cubic polynomial recommended; linear can cause convergence problems |

## Limitations & Assumptions

- The elastic seabed model has **no suction effects** -- normal damping acts only during penetration, not during extraction.
- The nonlinear soil model is **designed for soft clays and silty clays** -- it is not suitable for caprock, and requires very careful parameter selection for sand.
- **Implicit integration** may require a **shorter time step** with the nonlinear soil model compared to the elastic model.
- In the static analysis, the nonlinear soil model uses only **initial penetration** and **not in contact** modes -- it assumes penetration occurred as a single progressive event with no prior uplift/repenetration history. Effects of installation history cannot be modelled.
- The flat seabed model becomes increasingly unrealistic for slopes above **45 degrees** because bottom current remains horizontal.
- For 3D seabeds, **outside the data area the sea is infinitely deep** -- data must cover the full contact zone.
- The seabed normal resistance for lines is calculated using the **outer contact diameter** as the contact width -- embedment effects that might distribute load differently are not modelled.
- Seabed damping is always **zero when using implicit integration**.
- The nonlinear soil model **cannot be specified on a per-arc-length basis** for lines -- only elastic stiffnesses are available in seabed sections.
- Typical deep water soil properties: undrained shear strength at mudline 0-5 kPa, gradient 1.3-2 kPa/m, saturated density 1.4-1.6 te/m$^3$. Seabed soils are typically stronger in shallow water than in deep water.

## Related

- [[wave-theory.md]] -- Wave theory and the nominal depth concept used by the seabed reference depth
- [[current-modeling.md]] -- Current vertical stretching that adapts to seabed bathymetry
- [[../entities/Environment.md]] -- The Environment object where seabed shape and model are defined
- [[../entities/Line.md]] -- Line objects and their seabed interaction properties
- [[../entities/3DBuoy.md]] -- 3D buoy seabed contact at the buoy origin
- [[../entities/6DBuoy.md]] -- 6D buoy seabed contact at each vertex
