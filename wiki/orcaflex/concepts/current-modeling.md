---
title: "Current Modeling"
product: "OrcaFlex"
type: concept
topics: [current modeling, current profile, power law current, interpolated current, tabular current, vertical stretching, current ramping, wave-current interaction]
source_pages:
  [
    "Currenttheory.md",
    "Environment,Currentdata.md",
    "Environment,Tabularcurrentdata.md",
    "Environment,Variationschemecurrentdata.md",
    "Waves,Handlingofcurrent.md",
  ]
related_entities:
  [
    "../entities/Environment.md",
  ]
related_concepts:
  [
    "wave-theory.md",
    "wave-spectra.md",
    "seabed-modeling.md",
  ]
---
# Current Modeling

## What It Is

Current modeling in OrcaFlex is the definition of ocean current velocity (and optionally acceleration) fields that, together with waves and wind, define the environmental loading on model objects. Current contributes to drag forces via Morison's equation, produces steady drift loads on vessels, and influences the static equilibrium position of lines and risers. OrcaFlex provides two fundamentally different approaches to current specification:

- **Variation scheme**: A simplified model where current velocity is built from separate horizontal and vertical variation specifications. Fast to set up, suitable for simple profiles.
- **Tabular current**: A fully general model where current velocity and acceleration are specified as functions of time and/or 3D position on a complete grid. Flexible and powerful, supporting spatial and temporal variation, non-zero current acceleration, and barycentric interpolation between grid points.

## Why It Matters

Current is often the dominant steady environmental load on slender offshore structures. Incorrect current specification leads to wrong static equilibrium positions, which in turn affects dynamic response predictions. In deep water, current can vary significantly in both speed and direction with depth -- a simple surface-only specification will misrepresent loads on riser and mooring systems. The vertical stretching model allows a single vertical profile to adapt to varying seabed bathymetry, which is essential for sites with sloping or irregular seabeds. Current ramping during the build-up period is critical for models where current would otherwise drive lines into unrealistic contact configurations during the static analysis.

## Where It Applies

Current loading applies to lines, vessels, 6D buoys, and 3D buoys (in proportion to their submergence). Current contributes to Morison drag forces, vessel current loads (via current load coefficients or RAOs), and Froude-Krylov and added mass loads when current acceleration is non-zero. Multiple current data sets can be defined, with only one active at a time -- useful for analysing load cases with differing current conditions from a single base file.

## How It Works

### Variation Scheme Model

Current velocity is constructed from separate horizontal and vertical specifications:

**Horizontal variation**: A dimensionless multiplicative factor, optionally a function of $(X,Y)$ position. Applied at all depths. Can be negative to model reversing currents. A value of `~` means no horizontal variation.

**Vertical variation** -- two methods:

#### Interpolated Method

A reference current (speed and direction, generally taken as the surface current) is defined. A **current profile** table specifies multiplicative factors and rotation angles at discrete depths, relative to the reference. At each depth the current speed is the reference speed multiplied by the factor; the direction is the reference direction plus the rotation. Linear interpolation between depths. Above the shallowest depth and below the deepest depth, the nearest boundary value is used. Rotations are interpolated over the shortest route (e.g., 350 to 10 degrees passes through 0, not 180).

Reference speed and direction can be fixed, vary with simulation time, or be given by an external function. To specify absolute (not reference-relative) speeds and directions, set the reference speed to 1 and direction to 0.

#### Power Law Method

Current direction is fixed at all depths. Speed $S$ varies with position according to:

\begin{equation}
    S = S_\mathrm{b} +
    (S_\mathrm{f}-S_\mathrm{b}) \left[\frac{Z-Z_\mathrm{b}}{Z_\mathrm{f}-Z_\mathrm{b}}\right]^{1/p}
\end{equation}

where $S_\mathrm{f}$ and $S_\mathrm{b}$ are the speeds at the still water level and seabed, $p$ is the power law exponent, $Z_\mathrm{f}$ is the still water level $Z$ coordinate, and $Z_\mathrm{b}$ is the seabed $Z$ coordinate. A smaller exponent spreads decay evenly across the water column; a larger exponent concentrates decay near the seabed. The seabed speed cannot exceed the surface speed.

**Vertical stretching is always applied for power law currents.**

### Tabular Current Model

Current velocity $\vec{v}$ and acceleration $\vec{a}$ are specified as functions of time $t$ and/or position $\vec{x} \equiv (x, y, z)$ via a ten-column table: $(t, x, y, z, v_x, v_y, v_z, a_x, a_y, a_z)$. The grid is defined by:
- **Grid origin** $(X, Y, Z)$ in global coordinates
- **Grid azimuth** $\phi$ (rotation of local $x$-axis relative to global $X$)
- **Time origin** for mapping simulation time to table time

The data must form a **complete grid**: if there are $K$ distinct $t$ values, $L$ distinct $x$ values, $M$ distinct $y$ values, and $N$ distinct $z$ values, the table must contain exactly $K \times L \times M \times N$ rows. Variables without dependence are set to `N/A` (all entries in that column must then be `N/A`). The special **ditto** value (`"`) repeats the value from the row above. Data can be stored internally or in an external text file.

Interpolation between grid points uses **barycentric** interpolation. Outside the grid, **truncation** is applied (the nearest boundary value is used). The current is not automatically zero above the mean water level -- this follows OrcaFlex's standard policy of reporting fluid kinematics without automatic zeroing, relying on the proportion-wet principle to prevent erroneous loads.

### Vertical Stretching

When applied, the current at position $(X,Y,Z)$ is calculated by replacing $Z$ with a stretched coordinate:

\begin{equation}
    Z_\mathrm{s} = Z_\mathrm{f} + \lambda (Z - Z_\mathrm{f})
\end{equation}

where $\lambda = D_\mathrm{n}/D_\mathrm{b}$, $D_\mathrm{n}$ is the nominal depth, $D_\mathrm{b}$ is the seabed depth at $(X,Y)$, and $Z_\mathrm{f}$ is the still water level $Z$ coordinate. This arranges that current speed and direction are constant at all points on the seabed, at all points at MWL, at all points halfway down, and so on -- the profile stretches linearly to fit the actual water depth at each horizontal position.

Vertical stretching is primarily intended to provide horizontal variation of current based on water depth when the underlying current data has no explicit $(X,Y)$ dependence. It can also be applied with tabular data that already has $(X,Y)$ dependence -- useful for models with varying water depth where the current field was originally calculated assuming a flat seabed.

### Current Extrapolation

Above the still water level (or above the shallowest depth in an interpolated profile), the surface current value is applied. Below the deepest specified depth, the deepest value is applied -- including below the seabed. This is physically inconsistent with a non-horizontal seabed but is not usually important.

### Current Ramping

When current ramping is enabled, the static analysis is performed without current effects, and current is gradually introduced during the build-up period. This is essential when current would cause lines to come into contact in ways that the static analysis (which does not include line-line contact) cannot handle. For example, if current pushes a flexible line against a stiff pipe, the static analysis without contact modelling would place the flexible line on the wrong side. Ramping allows contact forces to develop naturally during the build-up as current increases.

### Wave-Current Interaction

For nonlinear wave theories, the wave is analysed assuming the current speed at the mean water level in the wave direction, $c_\textrm{mwl}$. The general current profile is then added by subtracting the uniform current used in the wave theory and adding the actual profile (see the wave-theory concept for the full formula). During the build-up period, ramping factors are incorporated. For Airy waves, current is simply added by linear superposition.

### Current Acceleration

The variation scheme model always assumes zero current acceleration. Non-zero current acceleration can only be specified using the tabular current model. Current acceleration is combined with wave acceleration for purposes of computing Froude-Krylov and added mass loads.

## Key Parameters & Tradeoffs

| Parameter | Effect | Guidance |
|-----------|--------|----------|
| Current model | Controls flexibility and complexity | Variation scheme for simple profiles; tabular for spatial/temporal variation or non-zero acceleration |
| Power law exponent $p$ | Controls shape of vertical decay | Low $p$ spreads decay evenly; high $p$ concentrates near seabed |
| Vertical stretching | Adapts profile to seabed bathymetry | Essential for non-horizontal seabeds with depth-dependent current |
| Current ramping | Excludes current from statics | Use when current drives lines into contact |
| Grid azimuth $\phi$ | Rotates tabular grid relative to global axes | Align with predominant current direction for simplest grid |
| Reference current | Defines baseline for variation scheme profile | Set speed=1 and direction=0 to use absolute profile values |

## Limitations & Assumptions

- The variation scheme model assumes **zero current acceleration**, even when current ramping or time-varying speed/direction are used.
- Power law current direction is **fixed at all depths** -- direction variation with depth requires the interpolated method or tabular model.
- Extrapolation below the deepest specified depth is **inconsistent with non-horizontal seabeds** (horizontal current below a sloping seabed).
- Wave-current interaction for nonlinear waves is a **compromise**: the wave is solved assuming uniform current at MWL, then the actual profile is superimposed.
- Current is not automatically zeroed above the mean water level -- this is handled by the proportion-wet principle instead.
- The tabular current grid must be **complete** ($K \times L \times M \times N$ rows) -- sparse or irregular data requires pre-processing.
- For flat seabeds with slopes, the current **remains horizontal** regardless of seabed inclination -- the model becomes increasingly unrealistic above 45 degrees slope.

## Related

- [[wave-theory.md]] -- Wave theory and wave-current interaction formulation
- [[wave-spectra.md]] -- Wave spectrum specification and random wave synthesis
- [[seabed-modeling.md]] -- Seabed definition and the nominal depth used in vertical stretching
- [[../entities/Environment.md]] -- The Environment object where current data sets are defined
