---
title: "Vessel"
product: "OrcaFlex"
type: entity
category: "object"
topics: ["vessel", "floating-body", "RAO", "drift", "QTF", "hydrodynamics", "mooring", "diffraction", "Froude scaling"]
source_pages:
  - "orcaflex/source-summaries/Vessels.md"
  - "orcaflex/source-summaries/Vesseldata.md"
  - "orcaflex/source-summaries/Vesseltypes.md"
  - "orcaflex/source-summaries/Vesseltheory,Framesofreference.md"
  - "orcaflex/source-summaries/Vesseltheory,RAOsandphases.md"
  - "orcaflex/source-summaries/Vesseltheory,Wavedriftandsumfrequencyloads.md"
  - "orcaflex/source-summaries/Vesseltheory,Impulseresponseandconvolution.md"
  - "orcaflex/source-summaries/Vesseltheory,Stiffness,addedmassanddamping.md"
  - "orcaflex/source-summaries/Vesseldata,Appliedloads.md"
  - "orcaflex/source-summaries/Vesseldata,Supports.md"
  - "orcaflex/source-summaries/Vesseldata,Calculationdata.md"
  - "orcaflex/source-summaries/Vesseldata,Prescribedmotion.md"
  - "orcaflex/source-summaries/Vesseldata,Harmonicmotion.md"
  - "orcaflex/source-summaries/Vesselmooringstiffnesscalculation.md"
  - "orcaflex/source-summaries/Vesselresponsereports.md"
  - "orcaflex/source-summaries/Vesseltheory,Currentandwindloads.md"
  - "orcaflex/source-summaries/Vesseldata,Airgap.md"
  - "orcaflex/source-summaries/Vesseldata,Externallycalculatedprimarymotion.md"
  - "orcaflex/source-summaries/Vesseldata,Morisonelements.md"
  - "orcaflex/source-summaries/Vesseldata,Inertiacompensation.md"
  - "orcaflex/source-summaries/Vesseltypes,RAOs.md"
  - "orcaflex/source-summaries/Vesseltypes,Stiffness,addedmassanddamping.md"
  - "orcaflex/source-summaries/Vesseltypes,WavedriftandsumfrequencyQTFs.md"
  - "orcaflex/source-summaries/Vesseltypes,Conventions.md"
related_entities:
  - "../entities/Line.md"
  - "../entities/6DBuoy.md"
  - "../entities/VesselType.md"
  - "../entities/Support.md"
  - "../entities/MorisonElement.md"
  - "../entities/Shape.md"
related_concepts:
  - "../concepts/vessel-RAOs.md"
  - "../concepts/vessel-impulse-response.md"
  - "../concepts/wave-drift-sum-frequency.md"
---
# Vessel

## Overview

A Vessel in OrcaFlex is a rigid floating body whose motion is fundamentally computed from hydrodynamic diffraction analysis results -- specifically Response Amplitude Operators (RAOs) and Quadratic Transfer Functions (QTFs). It is one of the Big Four core entity types and typically serves as the primary boundary condition at the sea surface, hosting mooring lines, risers, and other connected objects.

The defining characteristic of a Vessel is its use of diffraction-derived data: wave-frequency motion is determined either by displacement RAOs (which specify motion directly) or by wave load RAOs (which specify forces, then solved through the equation of motion). For low-frequency motion, Vessels support second-order wave drift loads via QTFs, with both Newman's approximation and full QTF methods available. This distinguishes Vessels from 6D Buoys, which do not use RAOs or QTFs at all.

Vessel data is split into two tiers: **vessel data** (case-specific: position, connection, calculation mode, prescribed motion) and **vessel type data** (reusable hydrodynamic properties: RAOs, QTFs, added mass, damping, stiffness, current/wind loads, drawing data). A single vessel type can be shared across multiple vessels with optional Froude scaling for different lengths. Vessel types support multiple named **draughts**, each with their own set of draught-dependent data.

## Purpose and Typical Use

Vessels are used for any large floating structure where wave diffraction is significant:

- **FPSOs, semi-submersibles, ships, and tankers** with known or computed hydrodynamic coefficients
- **TLPs (Tension Leg Platforms)** where sum-frequency QTF loads may excite high-frequency "ringing" modes
- **SPARs** when modelled with RAOs and diffraction data
- **Installation vessels and tugs** during pipe-lay, towing, or deployment operations
- **Any floating structure** serving as a mooring or riser hang-off point

Vessels can be driven by imposed motion (time history, prescribed, harmonic, or externally calculated) for scenarios where the vessel path is known a priori, such as ROV operations, installation manoeuvres, or simple test models. In their primary role, however, the vessel's motion is **calculated** by OrcaFlex from the included hydrodynamic effects and loads from connected child objects.

## Key Properties

### General Vessel Data

The vessel data form defines all case-specific properties for a particular vessel instance.

| Property | Description |
|----------|-------------|
| **Name** | User-defined identifier for the vessel |
| **Type** | The vessel type providing hydrodynamic data, selected from the vessel types library |
| **Draught** | Which named draught of the vessel type to use; cannot change during simulation |
| **Length** | The vessel's characteristic length. If different from the vessel type length, all vessel type data is Froude-scaled (lengths by $R$, masses by $R^3$, times by $R^{1/2}$, where $R$ = VesselLength / VesselTypeLength) |
| **Connection** | **Free** (full calculation options), **Fixed** (no motion), **Anchored** (fixed position), or connected as child to a parent object. Only **free** vessels can be included in frequency domain dynamics |
| **Initial position** ($x, y, z$) | Connection coordinates of the vessel origin at simulation start |
| **Initial orientation** | Three Euler angles: **heading** (about $V_\mathrm{z}$), **trim** (about new $V_\mathrm{y}$), **heel** (about final $V_\mathrm{x}$), applied in that order |
| **Characteristic scales** | Found on the all objects data form. Directly affects convergence criteria for iterative solvers |

**Warning:** Unless the vessel scales uniformly in all dimensions, Froude scaling introduces errors and should not normally be used. OrcaFlex issues a warning when non-uniform scaling is implied.

**Note:** The vessel $z$ coordinate of a free vessel can only be changed by editing the vessel data form; mouse dragging in the $z$-direction is prevented.

### Vessel Types

Vessel types are reusable libraries of hydrodynamic data. A single vessel type can serve multiple vessels, avoiding data duplication.

| Vessel Type Property | Description |
|----------------------|-------------|
| **Structure** | Type length (all-draught), plus draught-specific mass, inertia tensor, and centre of mass |
| **Conventions** | RAO and QTF sign/direction conventions, phase conventions, symmetry, QTF data source conventions (all-draught) |
| **Displacement RAOs** | 1st-order motion response per unit wave amplitude, per direction and period (draught-specific) |
| **Wave Load RAOs** | 1st-order wave forces and moments per unit wave amplitude (draught-specific) |
| **Wave Drift QTFs** | Second-order difference-frequency loads; Newman's approximation (diagonal only) or full QTFs (draught-specific) |
| **Sum Frequency QTFs** | Second-order sum-frequency loads; always full QTFs (draught-specific) |
| **Sea State RAOs** | Modification of the sea state around the vessel due to diffraction and radiation (draught-specific) |
| **Stiffness, Added Mass, Damping** | Hydrostatic stiffness matrix, added mass and damping matrices -- constant or frequency-dependent (draught-specific) |
| **Other Damping** | Additional damping sources, e.g. viscous roll damping (draught-specific) |
| **Current and Wind Loads** | OCIMF-format drag coefficients, areas, and area moments (draught-specific) |
| **Drawing** | Wire frame and shaded drawing data for 3D visualisation (all-draught) |

A **default vessel type** ships with OrcaFlex: a 103 m tanker in 400 m water depth, with data from NMIWave diffraction analysis. It has a significant heave resonance in beam seas at 7 s period. The default data should only be used if your vessel is genuinely similar to this tanker and you have no better data.

#### RAO Conventions

RAOs (both displacement and wave load) are the central hydrodynamic input for Vessels. OrcaFlex supports a flexible conventions system to accept data from many diffraction programs without manual conversion:

| Convention | Options |
|-----------|---------|
| **Translational RAOs** | Always non-dimensional (m/m) for displacement; force/amplitude (kN/m) for loads |
| **Rotational displacement RAOs** | Per unit wave amplitude (deg/m), per unit max wave slope (non-dimensional), or per unit wave steepness (non-dimensional x $\pi$) |
| **Rotational units** | Degrees or radians |
| **Wave reference** | Period, angular frequency, or frequency |
| **Phase** | Lead or lag, degrees or radians, relative to crest/trough/zero up-crossing/zero down-crossing passing the phase origin |
| **Directions (positive sense)** | Right-handed with Z up and clockwise positive (most common); configurable |
| **Symmetry** | None, xz plane, yz plane, both xz and yz planes, or circular |

**Five things to verify** when importing RAO data from any source:
1. RAO origin and phase origin coordinates relative to the vessel origin
2. Wave direction convention (OrcaFlex: 0 degrees = waves from astern, 90 degrees = starboard side)
3. Which directions are positive for each DOF
4. Rotational RAO units (degrees per metre vs. non-dimensional)
5. Phase convention (lag vs. lead, reference time point)

OrcaFlex uses complex-valued linear interpolation for RAOs on both direction and period, which gives better results than interpolating amplitude and phase separately. For periods shorter than the shortest in the table, OrcaFlex assumes a zero-amplitude response at zero period (overriding any user-supplied non-zero value) and interpolates. For periods longer than the longest in the table, the longest-period RAO is reused. A warning is issued if wave components lie outside the covered range.

#### Added Mass and Damping

Two methods are offered:

| Method | Behaviour |
|--------|-----------|
| **Constant** | A single $6 \times 6$ added mass matrix and a single $6 \times 6$ damping matrix. Choose values appropriate to the expected vessel motion frequency |
| **Frequency dependent** | Multiple $6 \times 6$ matrix pairs, one per specified frequency/period. OrcaFlex computes an impulse response function (IRF) from the damping data and applies it via a convolution integral at each time step |

For frequency-dependent data, the matrices must obey the Kramers-Kronig relations. If the added mass does not appear to converge towards the infinite-frequency limit estimated by OrcaFlex, the data may be inconsistent and results may be unreliable.

The IRF is truncated at a **cutoff time** (user-specified or automatically determined from a cutoff tolerance) to prevent simulations from slowing down as time progresses. A smoothing function $c(\tau) = \exp[-(3\tau/T_c)^2]$ is applied to avoid negative damping artifacts. For multibody groups, the matrices expand to $6N \times 6N$ where $N$ is the number of vessels.

#### Hydrostatic Stiffness

Two stiffness methods are available:

| Method | Description |
|--------|-------------|
| **Displacement** | Standard method for most vessels. Uses Archimedes' principle and requires a closed wet hull surface. Only heave, roll, and pitch rows are specified in the $3 \times 3$ stiffness matrix. If the centre of buoyancy is given explicitly, OrcaFlex removes the linearised moment arm contributions from the stiffness matrix and applies weight/buoyancy forces at their instantaneous positions, capturing the nonlinear moment arm effects |
| **Sectional** | More general; no requirement for a closed hull. All six rows of the stiffness matrix are specified. Used when the wet hull surface is open-ended in the datum configuration |

When calculating roll and pitch angles for the stiffness load under the filtering calculation mode, two angle methods are available: **orientation** (decompose the orientation matrix into Euler angles) and **subtraction** (subtract datum heel/trim from instantaneous primary frame angles). The orientation method is recommended for vessels with significant non-zero datum trim.

#### QTF Data (Second Order Loads)

Wave drift QTFs can be specified by either:

- **Newman's approximation**: Only diagonal (mean drift) QTF values are required -- real-valued, signed, no phase data. Off-diagonal values are approximated by the geometric mean of diagonal values (Standing, Brendling, and Wilson formulation). Much less data and lower computational cost ($\propto n$ vs. $\propto n^2$).
- **Full QTFs**: Complete four-dimensional QTF matrices ($\beta_1, \beta_2, \tau_1, \tau_2$) with complex-valued amplitudes and phases. More accurate but much more data-intensive.

Sum frequency QTFs always require the full QTF method; there is no Newman equivalent.

Full QTF data can be reduced by specifying only the upper or lower triangle of period pairs (OrcaFlex uses symmetry to fill in the rest) and by using unidirectional data ($\beta_1 = \beta_2$ only) where the sea state has limited directional spread. QTF cutoff periods taper computation to relevant frequency ranges.

**Warning:** The Newman approximation can be poor in shallow water or with significant spread of wave directions. The full QTF method is preferable in such cases.

### Applied Loads

Two forms of external applied loads can be placed on a vessel:

| Load Type | Behaviour | Use Case |
|-----------|-----------|----------|
| **Global loads** | Do not rotate with the vessel. Components are with respect to global axes | Fixed-direction forces, e.g. a constant towing force |
| **Local loads** | Rotate with the vessel. Components are with respect to vessel axes | Thrusters, thrust forces that follow the vessel |

Both use a specified **point of application** in vessel coordinates. Force/moment components can be constant, time-varying (via variable data or Python), or supplied by an external function. Applied loads only affect vessel position and motion when the relevant degrees of freedom are included in the analysis and primary motion is set to a calculated option.

### Calculation: Primary and Superimposed Motion

The calculation page on the vessel data form provides comprehensive control over how vessel motion is determined. Vessel motion uses a two-tier system: **primary motion** (the main vessel position) and **superimposed motion** (a harmonic or time-history offset added to the primary position).

#### Static Analysis

For a free vessel, the static analysis can find the equilibrium position:

| Option | Behaviour |
|--------|-----------|
| **None** | Vessel remains in initial position (not necessarily equilibrium) |
| **3 DOF** | Adjusts X, Y, and heading only; Z, heel, and trim remain at initial values |
| **6 DOF** | Finds equilibrium for all six degrees of freedom |

In the static analysis there are no waves, so many load effects (1st order wave load, sum frequency QTF, added mass/damping, manoeuvring and other damping) are zero; wave drift load only includes the mean drift load.

#### Time Domain Primary Motion

| Mode | Description |
|------|-------------|
| **None** | Vessel fixed at static position |
| **Prescribed** | Drive the vessel along a predetermined path using speed, direction, and rate of turn for each simulation stage |
| **Calculated (3 DOF)** | OrcaFlex calculates surge, sway, yaw from included effects; no heave/roll/pitch primary motion |
| **Calculated (6 DOF)** | All six DOFs calculated from included effects |
| **Time history** | Motion defined by tabular time histories of X, Y, Z and three rotations |
| **Externally calculated** | Motion computed programmatically by a user-written external function, returning position, orientation, velocity, angular velocity, acceleration, and angular acceleration |

#### Superimposed Motion

| Mode | Description |
|------|-------------|
| **None** | No offset; vessel is at the primary position |
| **RAOs + harmonics** | Wave-generated motion from displacement RAOs plus optionally additional harmonic motions (e.g. pre-calculated slow drift) |
| **Time history** | Offset defined by tabular time histories of all six DOFs |

#### Primary Motion Treatment

For time domain analysis with mixed low-frequency and wave-frequency content, you choose whether **primary motion is treated as** all low frequency, all wave frequency, or both. When both, a **dividing period** separates the LF and WF components. The dividing period should ideally be well above the highest period of significant wave-frequency response and well below the lowest period of significant slow-drift response.

#### Frequency Domain Motion

Low frequency motion can be: **None**, **Calculated (3 DOF)**, or **Calculated (6 DOF)**.
Wave frequency motion can be: **None**, **Displacement RAOs**, **Calculated (3 DOF)**, or **Calculated (6 DOF)**.

### Included Effects

Ten vessel load effects can be individually toggled (ticked) for inclusion in analysis:

1. **Applied loads** -- data from the applied loads page
2. **Wave load (1st order)** -- from wave load RAOs
3. **Wave drift load (2nd order)** -- from wave drift QTFs (includes mean drift in statics)
4. **Wave drift damping** -- modifies QTF values for encounter effects (requires wave drift load)
5. **Sum frequency load (2nd order)** -- from sum frequency QTFs
6. **Added mass and damping** -- from added mass/damping matrices
7. **Manoeuvring load** -- no separate data; uses added mass data
8. **Other damping** -- additional damping (e.g. viscous roll damping)
9. **Current load** -- OCIMF current drag
10. **Wind load** -- OCIMF wind drag (only if "include wind loads on vessels" is enabled globally)

Included effects only influence vessel static position if static analysis is other than **none**. In time domain, they only influence motion if primary motion is a calculated form. In frequency domain, they only affect motion if the corresponding LF/WF motion is a calculated form, and each effect is associated with either LF, WF, or both.

### Calculation Mode

Two calculation modes control how diffraction analysis data is applied and how quadratic double-counting is avoided:

| Mode | Behaviour |
|------|-----------|
| **Filtering** | Diffraction loads are applied using heading frames and filtered heading frames. QTF data are used unmodified. Recommended when QTFs come from non-diffraction sources (e.g. model tests) or when displacement RAOs are from a different source than other vessel type data |
| **QTF modification** | Common second order loads are subtracted from input QTF data before dynamic calculations, so the quadratic part of vessel loading is included only once. Addresses unrealistically large rotational responses in long slender vessels with low roll stiffness. Requires displacement RAO data to be available. Not implemented for sectional stiffness method |

In cases well-modelled by diffraction theory, both modes give similar behaviour.

**Warning:** The QTF modification assumption that displacement RAOs match the motion used in the diffraction analysis QTF calculation can be invalid if displacement RAOs were altered or obtained from a different source.

### Prescribed Motion

When primary motion is **prescribed**, the vessel is driven along a predetermined path. For each simulation stage, you define:

- **Speed**: constant speed throughout the stage, or a **speed change** (resulting in uniform acceleration)
- **Direction**: relative to global X or relative to vessel heading (interpreted as an azimuth)
- **Rate of turn**: angle change per second applied to heading throughout the stage

If direction is specified relative to vessel heading and rate of turn is non-zero, the velocity direction varies during the stage. Negative speeds are permitted.

**Warning:** Prescribed motion can produce velocity discontinuities at stage boundaries, causing transients. OrcaFlex warns at simulation start if this will occur.

### Harmonic Motion

When superimposed motion is **RAOs + harmonics**, you can define additional single-period sinusoidal motions (e.g. pre-calculated vessel slow drift):

| Property | Description |
|----------|-------------|
| **Period** | Applies to all 6 DOFs for this harmonic |
| **Amplitude** | Directly in length units (surge/sway/heave) or degrees (roll/pitch/yaw). Not relative to wave amplitude |
| **Phase lag** | From simulation time origin ($t=0$) to maximum motion. Phase = $360\,[(t_\mathrm{max}/p) \bmod 1]$ |

**Warning:** If harmonic motions model pre-calculated slow drift and the vessel initial position or wave data is changed, slow drift phases normally need corresponding adjustment.

### Supports

Supports are sets of cylinders rigidly fixed to a Vessel (or 6D Buoy) that contact with and support specified lines. They are defined on a separate support data form and can be used to model line routing over vessel structures.

### Morison Elements

Collections of cylinders rigidly attached to a vessel that attract hydrodynamic loads via the Morison equation. Defined on a separate Morison elements data form.

### Air Gap

Air gap reporting points define positions on the vessel (in vessel local frame) at which vertical clearance above the instantaneous scaled sea surface is reported. Useful for quantifying expected under-deck clearance for platforms and large vessels. Each point has an associated sea surface scaling factor.

### Inertia Compensation

When a vessel type is derived from diffraction analysis of the complete floater (hull + superstructure), but the superstructure is also explicitly modelled in OrcaFlex with separate objects, the superstructure mass and inertia would be double-counted. Inertia compensation data allow subtraction of the superstructure's mass and moment of inertia tensor from the vessel type so that the vessel type represents only the hull. The compound properties report can conveniently provide the required superstructure values.

### Mooring Stiffness

After static analysis completes (statics complete state), a **mooring stiffness report** computes the $6 \times 6$ stiffness matrix (or $6N \times 6N$ for $N$ selected vessels) contributed by all objects connected to the vessel(s), **excluding** any vessel hydrostatic stiffness. This is intentional: the resulting matrix is suitable as input to an external diffraction analysis program, which will separately compute the hydrostatic contribution. The full system stiffness is calculated and then reduced via Guyan reduction. The report is not available for vessels connected via indirect constraints, constraints with free internal DOFs, or double-sided constraints.

### Results and Reports

#### Vessel Results (from simulation)

Time domain and frequency domain simulations produce extensive vessel results including:
- Position, velocity, and acceleration in all six DOFs
- Wave drift and sum frequency QTF loads (reported using internally modified QTFs, so they exclude common nonlinear loads)
- Air gap results at specified reporting points
- Force and moment components from each included effect
- Support contact forces

#### Vessel Response Reports

Available from the results menu at any time (no simulation required). These reports are based on the vessel type's **displacement RAOs** and small-angle theory:

| Report | Content |
|--------|---------|
| **Report RAOs** | RAO amplitudes and phases at user-specified output points, accounting for RAO origin offset, direction interpolation, and Froude scaling. Reported for position, velocity, and acceleration in all six DOFs, plus Z above wave |
| **Report spectral response** | Significant amplitude ($2m_0^{1/2}$), most probable maximum for a storm duration, and average period ($(m_0/m_2)^{1/2}$), computed from the response spectrum (RAO x wave spectrum) |

Phase origins can be set to either the RAO phase origin or each individual output point. RAOs can be reported in the vessel type's conventions or in Orcina default conventions.

**Warnings:** Spectral response reports assume all spectral energy is in the given wave direction (no directional spreading), that the spectrum is narrow-banded and Gaussian with Rayleigh-distributed extremes, and that the sea state remains constant (storm duration is short-term, hours not days/years). Z above wave does not account for wave surface disturbance due to the vessel's presence.

## How Vessel Motion Works

### Frames of Reference

Vessels use more frames of reference than any other OrcaFlex object:

| Frame | Definition |
|-------|------------|
| **Vessel frame** ($\Vxyz$) | The local vessel axes. $V_\mathrm{x}$ = surge, $V_\mathrm{y}$ = sway, $V_\mathrm{z}$ = heave. The vessel origin is arbitrary but all vessel type data reference it. For symmetric vessel types, the origin must lie on the plane(s) of symmetry |
| **Primary frame** | Instantaneous frame whose motion is defined using only primary motion. Superimposed motion is applied relative to this frame |
| **Diffraction frame** | Has a constant rotational offset from the primary frame such that its $z$-axis is perpendicular to the still water surface when the vessel is in datum orientation. This is the frame in which diffraction loads (stiffness, added mass, damping) are applied |
| **Heading frames** | Frames with horizontal $x$-$y$ plane, aligned to the still water surface. Used in filtering calculation mode |
| **Primary low frequency frame** | Motion defined by the low-frequency part of filtered primary motion |
| **Primary low frequency heading frame** | Like the PLF frame but with roll and pitch suppressed ($z$-axis always vertically upwards) |

### RAO-Based Motion

When displacement RAOs are applied (superimposed motion = RAOs + harmonics), each DOF's motion for a given wave direction and period is:

\begin{equation}
x = R\ a\ \cos(\omega t - \phi)
\end{equation}

where $x$ is vessel displacement, $a$ and $\omega$ are wave amplitude and frequency, and $R$ and $\phi$ are the RAO amplitude and phase lag. Phase lag is measured from the time the wave crest passes the RAO origin until maximum positive excursion.

When wave load RAOs are used with calculated primary motion, OrcaFlex applies the first-order wave forces and solves the vessel's equation of motion including added mass, damping, stiffness, and all other included effects and connected-object loads.

### Second-Order Loads

Second-order wave loads are quadratic in wave amplitude and arise from pairs of wave components:

- **Wave drift load** (difference-frequency): Sum of contributions from component pairs at frequency $\omega_i - \omega_j$. The constant (zero-frequency) contribution is the mean wave drift load. Low-frequency contributions drive slow-drift motion.
- **Sum frequency load**: Sum of contributions at $\omega_i + \omega_j$. Can excite high-frequency structural modes (ringing).

Both are computed from QTF data:

\begin{align}
\text{Wave drift load} &= \sum_{i=1}^n \sum_{j=1}^n \Re \left\{
    Q_\mathrm{d}(\beta_i,\beta_j,\tau_i,\tau_j)\ a_i\ a_j\ \exp[ i(\omega_i-\omega_j)t - (\phi_i-\phi_j) ]
\right\} \\
\text{Sum frequency load} &= \sum_{i=1}^n \sum_{j=1}^n \Re \left\{
    Q_\mathrm{s}(\beta_i,\beta_j,\tau_i,\tau_j)\ a_i\ a_j\ \exp[ i(\omega_i+\omega_j)t - (\phi_i+\phi_j) ]
\right\}
\end{align}

### Wave Drift Damping

Wave drift damping accounts for the effect of vessel low-frequency velocity on wave drift loads, using an encounter-effects approach (Aranha, extended by Molin). It is applied only to surge and sway wave drift loads, not to sum frequency loads. For Newman QTFs, modified diagonal QTF values are:

\begin{equation}
Q_\mathrm{de}(\beta,\beta,\tau,\tau) = A_\mathrm{e}\ Q_\mathrm{d}(\beta_\mathrm{e},\beta_\mathrm{e},\tau_\mathrm{e},\tau_\mathrm{e})
\end{equation}

where $A_\mathrm{e}$ is the Aranha scaling factor, and $\beta_\mathrm{e}$, $\tau_\mathrm{e}$ are encounter direction and period accounting for the vessel velocity relative to current.

**Warning:** Wave drift damping theory assumes vessel velocity is small compared to wave speed. OrcaFlex limits the Aranha factor to be non-negative, so wave drift damping can cancel but not reverse a wave drift load contribution.

### Impulse Response and Convolution

For frequency-dependent added mass and damping, OrcaFlex uses the Cummins-Wichers time-domain method. An impulse response function (IRF) is computed from the damping data:

\begin{equation}
\mat{IRF}(\tau) = c(\tau)\ \int_{f=0}^\infty 4\ \mat{B}(f)\ \cos(2\pi f \tau)\,df
\end{equation}

The total added mass and damping load at time $t$ is:

\begin{equation}
\vec{l}(t) = -\mat{A}(\infty)\ \vec{x}''(t) - \int_{\tau=0}^\infty \mat{IRF}(\tau)\ \vec{x}'(t-\tau)\,d\tau
\end{equation}

The infinite-frequency added mass matrix $\mat{A}(\infty)$ is either user-specified or estimated as the mean of estimates obtained from each specified frequency's data.

### Stiffness Load

#### Displacement Method

With centre of buoyancy unspecified:

\begin{equation}
\vec{l} = \vec{l}_0 - \mat{K}\vec{p}
\end{equation}

where $\vec{p}$ contains heave displacement and roll/pitch angles relative to the datum position. $\vec{l}_0$ is zero if the datum position is a free-floating equilibrium.

With centre of buoyancy specified, the moment arm contributions are removed from $\mat{K}$ to give $\mat{K'}$, and OrcaFlex applies weight at the centre of mass and buoyancy at the centre of buoyancy at every time step, capturing nonlinear moment arm effects precisely.

#### Sectional Method

Uses a full $6 \times 3$ stiffness matrix (all six force/moment rows). The equation is the same form but with all six components in $\vec{l}$.

### Current and Wind Loads

Current and wind loads use the OCIMF method, extended for moving vessels and for heave, roll, and pitch (OCIMF only covers surge, sway, and yaw):

\begin{equation}
f_\mathrm{x} = \tfrac12\ C_\mathrm{surge}\ \rho\ |\vec{v}|^2 A_\mathrm{surge}
\end{equation}

and similarly for the other five DOFs. The relative velocity $\vec{v}$ includes low-frequency primary motion but **not** wave-frequency or superimposed motion. Wind yaw rate drag is negligible. Current yaw rate drag uses a separate formulation with yaw rate drag factors $K_\mathrm{surge}$, $K_\mathrm{sway}$, $K_\mathrm{yaw}$.

**Warning:** Current and wind loads are for surface vessels only -- not suitable for submerged vessels. There is a danger of double-counting with manoeuvring load; if both are included, ensure yaw rate drag factors include only viscous contributions.

### Externally Calculated Primary Motion

When primary motion is **externally calculated**, an external function returns the full motion state (position, orientation, velocity, angular velocity, acceleration, angular acceleration) for a specified **origin point** on the vessel. If the **imposed motion consistent with solver** option is checked (implicit integration only), only position and orientation need to be returned; velocities and accelerations are determined by the solver.

## Relationships

| Relationship | Entities | Description |
|-------------|----------|-------------|
| **Shares hydrodynamic data** | [[../entities/VesselType.md\|VesselType]] | Each Vessel points to one VesselType, which defines all RAOs, QTFs, added mass, damping, stiffness, and drag data. Multiple Vessels can share one VesselType |
| **Hosts moorings/risers** | [[../entities/Line.md\|Line]] | Lines connect to Vessels via supports or direct connections. Vessel motion is a boundary condition for lines |
| **Alternative floating body** | [[../entities/6DBuoy.md\|6DBuoy]] | 6D Buoy is a rigid body without RAO-based motion. Use 6D Buoy when diffraction data is not available or when Morison-style loading is sufficient |
| **Line contact** | [[../entities/Support.md\|Support]] | Supports are cylinders rigidly fixed to a Vessel that contact and support lines |
| **Additional hydrodynamics** | [[../entities/MorisonElement.md\|MorisonElement]] | Morison elements are cylinders rigidly attached to a Vessel for additional hydrodynamic loads (e.g. for appendages not included in diffraction analysis) |
| **Contact/clearance** | [[../entities/Shape.md\|Shape]] | Shapes on the vessel can be used to detect contact with lines or other objects |

A Vessel can also connect as a child to a parent object. A **fixed** or **anchored** vessel does not move. A vessel connected to another parent has calculated (6 DOF) primary motion relative to its parent. Only a **free** vessel can be included in frequency domain dynamic analysis.

## Common Workflows

### 1. Selecting a Vessel Type and Importing RAOs

1. Create a new Vessel Type from the vessel types form
2. On the conventions page, set the RAO conventions to match your diffraction program's output
3. Import hydrodynamic data: OrcaFlex can import directly from OrcaWave, AQWA, WAMIT output files, or from generic text files with OrcaFlex-specific markers
4. Verify data using the **Check RAOs** button to graph RAO amplitudes and phases
5. Review the impulse response, added mass, and damping graphs for data consistency

### 2. Connecting Mooring Lines to a Vessel

1. On the vessel data form, ensure the vessel connection is **free**
2. Define supports at the required connection points on the vessel
3. Create lines and set their end connections to the vessel supports
4. Run static analysis to find the equilibrium position of the moored vessel
5. Use the **mooring stiffness report** to export the mooring stiffness matrix for external diffraction analysis if needed

### 3. Setting Up Vessel Supports

1. Define support types (cylinder geometry, friction, stiffness)
2. Create supports on the vessel data form, referencing the support types and specifying their positions on the vessel
3. Assign lines to the supports for contact modelling

### 4. Configuring Prescribed Motion

1. Set primary motion to **prescribed** on the calculation page
2. Define simulation stages with speed, direction, and rate of turn on the prescribed motion page
3. Check for velocity discontinuities at stage boundaries (OrcaFlex warns on simulation start)

### 5. Running Mooring Stiffness Calculation

1. Run the statics calculation to reach statics complete state
2. Select the vessel(s) in the model browser
3. Right-click and choose **report mooring stiffness**
4. The $6 \times 6$ (or $6N \times 6N$) stiffness matrix is reported in a spreadsheet, in both global and vessel axes
5. Export for use as input to an external diffraction analysis

### 6. Interpreting Vessel Results

1. Use the **vessel response reports** (no simulation needed) for quick RAO and spectral response assessment
2. Run a time domain or frequency domain simulation
3. Examine vessel results: positions, velocities, accelerations, QTF loads, air gap, support forces
4. Cross-check: QTF load results report internally modified QTFs that exclude common nonlinear loads

## Gotchas and Notes

### RAO Data Quality
- **No non-zero RAO at zero period**: OrcaFlex overrides any non-zero RAO value at zero period to zero and issues a warning. Include a zero-amplitude row at zero period in your RAO tables to avoid this.
- **Extrapolation to long periods**: If no RAO is given for period = infinity, OrcaFlex reuses the longest-period RAO. For free-floating vessels, the infinite-period displacement RAO can be derived from the fact that the vessel follows the surface.
- **Froude scaling and RAO periods**: If vessel length differs from vessel type length, the RAO periods are Froude-scaled. The scaled periods must cover the actual wave periods in the model.
- **Wave load RAOs require all six DOFs**: Even when using calculated (3 DOF) primary motion, all load RAO components must be populated (though only surge/sway/yaw are used for motion).
- **RAO direction spacing**: Keep direction steps to 30 degrees or less; larger intervals give poor interpolation.

### Displacement RAOs Required for QTF Modification
Even for a purely calculated vessel (using wave load RAOs), you must provide displacement RAO data if using the **QTF modification** calculation mode. Without them, no common second order loads can be subtracted, and QTF data will be used unmodified (potentially leading to double-counting).

### Froude Scaling Warnings
Froude scaling assumes the vessel is a perfect scaled replica of the vessel type in all dimensions. If scaling is not uniform, errors are introduced and OrcaFlex warns accordingly. Obtain vessel-specific diffraction data whenever possible instead of relying on Froude scaling.

### Phase Origins and Conventions
- The RAO phase origin and QTF phase origin are separate from the RAO origin and QTF origin. Verify all four positions are correctly set for your data.
- Phase conventions (leads/lags, crest/trough/zero-crossing) must match the diffraction program that generated the data. When importing, OrcaFlex can often set these automatically.
- The Orcina default convention is **phase lag** from wave **crest** to maximum positive excursion. OrcaFlex results follow a right-handed convention (see RAO theory for full table).

### Drift and QTF Sign Conventions
- Newman approximation QTF data are entered as signed real values (positive = in-phase, negative = exactly out-of-phase). Phase conventions do NOT apply to Newman QTFs.
- For full QTFs, the amplitude and phase convention set on the vessel type conventions page applies.

### Slow Drift Phase Sensitivity
If you use harmonic motions to model pre-calculated vessel slow drift, changing the vessel's initial position (in the wave direction) or wave data requires corresponding adjustment of slow drift phases. This is because such changes shift the timing of when wave features reach the vessel.

### Calculation Mode Selection
- **Filtering** mode keeps QTF data unchanged and filters primary motion to avoid quadratic double-counting. It is robust when displacement RAOs come from a different source than other vessel type data.
- **QTF modification** mode subtracts common second order loads from QTF data. It can help with unrealistically large rotational responses in long slender vessels with low roll stiffness. It is not available with sectional stiffness.
- Both modes typically give similar results for vessels well-modelled by diffraction theory.

### Convolution Integral Cutoff
- The IRF cutoff time trades accuracy against simulation speed. Too short a cutoff introduces approximation errors; too long slows the simulation.
- The idealised vs. realised damping curves on the IRF graphs help you judge the effect. Check diagonal components for the most relevant excited DOFs.
- Cutoff effects are time-domain only; frequency-domain analyses do not use the IRF and show only idealised damping curves.

### Inertia Compensation and Double-Counting
When a diffraction analysis models both hull and superstructure as one body, but you also model the superstructure explicitly in OrcaFlex, the superstructure inertia is double-counted. Use inertia compensation to subtract it. The compound properties report (with the vessel as reference origin) provides the needed values conveniently.

### Vessel Symmetry Constraints
If you specify symmetry for a vessel type, all RAO origins, QTF origins, and phase origins **must** lie on all planes of symmetry (or on the vertical axis for circular symmetry). For bidirectional full QTFs with a plane of symmetry, data must cover the full 360-degree range of directions -- symmetry does not reduce the required bidirectional QTF data.

### Air Gap Limitations
- Z above wave does **not** account for wave surface disturbance (diffraction/radiation) due to the vessel's presence.
- Spectral values for Z above wave acceleration cannot be reported, and only significant amplitude can be reported for velocity, because the RAO does not decay to zero at zero period, so spectral moment integrals do not converge.

### Multi-Body Interactions
For multibody groups (multiple vessels whose hydrodynamic interaction is captured through $6N \times 6N$ added mass and damping matrices), the impulse response function and convolution integral expand accordingly. The IRF graphs add row vessel and column vessel selectors to navigate the $36N^2$ DOF pairs.

### Externally Calculated Primary Motion
When using externally calculated primary motion, you specify an origin point whose motion the external function describes. This is separate from other origins (RAO origin, added mass reference origin, etc.). If **imposed motion consistent with solver** is enabled, only position/orientation are used; returned velocities and accelerations are ignored.

## See Also

- [[../entities/Line.md|Line]] -- commonly connected to vessels for moorings and risers
- [[../entities/6DBuoy.md|6D Buoy]] -- rigid body alternative without RAO-based motion
- [[../entities/VesselType.md|VesselType]] -- reusable hydrodynamic property sets (RAOs, QTFs, etc.)
- [[../entities/Support.md|Support]] -- cylinders rigidly attached to vessels for line contact
- [[../entities/MorisonElement.md|MorisonElement]] -- additional hydrodynamic cylinders on vessels
- [[../concepts/vessel-RAOs.md|Vessel RAOs]] -- RAO theory, conventions, and quality
- [[../concepts/vessel-impulse-response.md|Vessel Impulse Response]] -- time-domain added mass and damping via convolution
- [[../concepts/wave-drift-sum-frequency.md|Wave Drift and Sum Frequency Loads]] -- second-order load theory
