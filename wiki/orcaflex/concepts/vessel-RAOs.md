---
title: "Vessel RAOs and Phase Conventions"
product: "OrcaFlex"
type: concept
topics: [vessel theory, RAO, displacement-RAO, wave-load-RAO, phase conventions, primary motion, convolution, sea-state response]
source_pages:
  - "../source-summaries/Vesseltheory,RAOsandphases.md"
  - "../source-summaries/Vesseltheory,Wavedriftandsumfrequencyloads.md"
  - "../source-summaries/Vesseltheory,Framesofreference.md"
related_entities:
  - "../entities/Vessel.md"
  - "../entities/VesselType.md"
related_concepts:
  - "vessel-impulse-response.md"
  - "vessel-frames-of-reference.md"
  - "wave-drift-sum-frequency.md"
---
# Vessel RAOs and Phase Conventions

## What It Is

A Response Amplitude Operator (RAO) quantifies how a floating vessel responds to a regular wave of unit amplitude. For each degree of freedom (surge, sway, heave, roll, pitch, yaw), each wave direction, and each wave period, the RAO provides two numbers: an **amplitude** (magnitude of vessel response per unit wave amplitude) and a **phase** (timing of the response relative to the passing wave).

OrcaFlex uses two distinct types of RAO:

- **Displacement RAOs** define vessel motion directly. For example, a surge displacement RAO of 0.5 in a wave of height 4 m means the vessel surges between -1 m and +1 m. A pitch RAO of 0.5 deg/m means the vessel pitches between -1 deg and +1 deg.

- **Wave load RAOs** define the force and moment that a wave exerts on the vessel. OrcaFlex then solves the vessel's equation of motion using these forces together with the vessel's mass, inertia, and other loads (stiffness, damping, added mass). A surge force RAO of 300 kN/m in a wave of height 6 m produces a surge force varying between -900 kN and +900 kN. Rotational wave load RAOs must be expressed per unit wave amplitude (moment per unit length).

RAOs are typically obtained from a diffraction analysis (e.g. OrcaWave, WAMIT, AQWA) performed in the frequency domain. They vary with vessel type, draught, wave direction, forward speed, and wave period/frequency.

## Why It Matters

RAOs are the foundation of first-order wave loading on vessels. Getting RAO conventions wrong -- particularly the phase sign -- is one of the most common and consequential errors in OrcaFlex vessel modelling. A sign error in phase produces vessel motions that are exactly out of phase with the waves, which can go unnoticed in pre-processing but produce completely wrong dynamic responses, line tensions, and connection loads.

Even with correct conventions, RAOs must span a sufficient period range. If the RAO data do not cover the wave periods present in the sea state, OrcaFlex must extrapolate, introducing potentially significant errors. Understanding how RAOs are used internally -- convolved with the wave elevation time history to produce first-order vessel motion -- helps the analyst diagnose unexpected results and verify data quality before running expensive time-domain simulations.

## Where It Applies

RAOs apply to vessels with diffraction-based hydrodynamic data. They are relevant whenever:

- Vessel primary motion is **calculated** (not prescribed or excluded) and includes wave frequency content.
- The included effects specify first-order wave loading.
- The vessel type has either displacement RAOs or wave load RAOs defined.
- Diffraction analysis data is being used in either filtering or QTF modification calculation mode.

RAOs are not used for vessels modelled via the sectional stiffness method or for submerged vessels (Morison-type loading). They are specific to surface vessels where potential-flow diffraction theory is appropriate.

## How It Works

### Orcina Phase Convention

OrcaFlex defines the vessel response $x$ for a given DOF as

\begin{equation}
x = R\ a\ \cos(\omega t - \phi)
\end{equation}

where:
- $a$ and $\omega$ are the wave amplitude and angular frequency
- $R$ is the RAO amplitude (response per unit wave amplitude)
- $\phi$ is the **phase lag**: the delay from the instant the wave crest passes the RAO origin to the instant of maximum positive excursion.

Using phase **lag** (not lead) is critical. The reference event is the wave crest at the RAO origin. This convention is applied to both displacement RAOs and wave load RAOs.

### Convolution with Wave Elevation

In a time-domain simulation, the vessel experiences a sea state composed of many regular wave components. The first-order vessel response is the superposition of the RAO-weighted contributions from each wave component. If wave component $i$ has amplitude $a_i$, angular frequency $\omega_i$, and phase lag $\phi_i$ at the RAO origin at $t=0$, the wave elevation at the RAO origin is

\begin{equation}
\eta(t) = \sum_i a_i \cos(\omega_i t - \phi_i)
\end{equation}

and the resulting vessel displacement for a DOF with RAO amplitude $R(\omega_i,\beta_i)$ and RAO phase $\phi_R(\omega_i,\beta_i)$ at relative heading $\beta_i$ is

\begin{equation}
x(t) = \sum_i R(\omega_i,\beta_i)\ a_i\ \cos\!\big(\omega_i t - \phi_i - \phi_R(\omega_i,\beta_i)\big)
\end{equation}

This convolution of the wave spectrum with the RAO transfer function produces the vessel's wave-frequency (first-order) motion. The vessel's inertia, added mass, damping, and stiffness together determine whether displacement RAOs or load RAOs are the appropriate input -- the two are related through the vessel's equation of motion, but OrcaFlex uses whichever you provide.

### OrcaFlex Output Convention (Right-Handed)

All OrcaFlex results use a right-handed output convention, independent of the input data convention:

| DOF | Positive direction |
|-----|-------------------|
| Surge | Forward |
| Sway | To port |
| Heave | Up |
| Roll | Starboard down |
| Pitch | Bow down |
| Yaw | Bow to port |

### Period Interpolation and Extrapolation

OrcaFlex interpolates RAO data linearly between the periods (or frequencies) provided by the user. For periods outside the user-specified range, OrcaFlex extrapolates. The default long-period (zero-frequency) limiting value for wave load RAOs and QTFs is zero, which is theoretically correct for a free-floating body that behaves like a cork and does not disturb very long waves. For fixed or firmly moored vessels, this default may be inappropriate.

At the short-period end, data are truncated: if no value is given for $\tau=0$, the limiting value is taken equal to the value at the shortest period in the data.

If a significant portion of wave energy falls outside the period range covered by the RAO data, extrapolation errors can be substantial. Users should ensure that RAO data span the full range of wave periods present in the sea state.

## Key Parameters & Tradeoffs

**Wave direction convention**: OrcaFlex uses 0 deg = waves from astern, 90 deg = starboard side. This must be reconciled with the diffraction analysis convention. Input data may label directions differently; the user is responsible for correct mapping.

**Five convention checks for input data**:
1. Coordinates of the RAO origin and phase origin relative to the vessel origin
2. Wave direction convention (heading definition)
3. Positive direction for each DOF in the input coordinate system
4. Units of rotational RAOs (degrees/metre, degrees/degree of wave slope, etc.)
5. Phase convention (lag vs. lead, and reference event -- crest, trough, or zero up-crossing)

**Displacement vs. load RAOs**: Displacement RAOs are simpler to interpret but couple the vessel hydrodynamic response to a specific mass distribution. Load RAOs are more fundamental but require OrcaFlex to solve the equation of motion, adding reliance on correct mass, stiffness, added mass, and damping data.

**RAO quality checks**: Before running full simulations, plot RAO amplitude against period for each DOF and heading. Look for smooth variation, physically reasonable peak frequencies (near the vessel natural periods), and consistency between adjacent headings. Discontinuities or erratic phase jumps often indicate diffraction analysis mesh problems or convergence failures.

## Limitations & Assumptions

- RAOs assume **linear wave theory**: vessel response is proportional to wave amplitude. This breaks down in steep waves where nonlinear hydrodynamic effects (e.g. viscous damping, green water on deck) become important.
- RAOs derived from diffraction analysis assume **small vessel motions** relative to the hull dimensions. Large-amplitude motions violate the linearisation.
- Displacement RAOs implicitly couple the hydrodynamic response to the vessel's mass distribution and stiffness. If the vessel mass or ballast configuration differs from the diffraction model, displacement RAOs become inaccurate.
- Wave load RAOs decouple the hydrodynamic forcing from the vessel's mechanical response, but the vessel's equation of motion must still be correctly parameterised.
- Extrapolation of RAO data beyond the specified period range is a linear approximation that may not reflect the true infinite-frequency or zero-frequency limit of the vessel response.

## Related

- [[../entities/Vessel.md]] -- the vessel object to which RAOs are applied
- [[../entities/VesselType.md]] -- the vessel type data that define RAO tables and conventions
- [[vessel-frames-of-reference.md]] -- the reference frames (RAO origin, phase origin, vessel axes) that RAOs depend on
- [[vessel-impulse-response.md]] -- time-domain treatment of frequency-dependent added mass and damping, which interacts with RAO-based motion
- [[wave-drift-sum-frequency.md]] -- second-order wave loads (QTFs), which share period interpolation logic and phase conventions with RAOs
