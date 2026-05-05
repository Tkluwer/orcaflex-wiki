---
title: "Wave Theory in OrcaFlex"
product: "OrcaFlex"
type: concept
topics: [wave theory, regular waves, random waves, Airy wave, Dean stream function, Stokes' 5th, cnoidal, nonlinear waves, kinematic stretching, wave kinematics, Ursell number, breaking waves]
source_pages:
  [
    "Wavetheory.md",
    "Waves,Nonlinearwavetheories.md",
    "Waves,Rangesofapplicability.md",
    "Waves,Deanstreamfunctiontheory.md",
    "Waves,Stokes'5th.md",
    "Waves,Cnoidaltheory.md",
    "Waves,Particlekinematics.md",
    "Waves,Kinematicstretching.md",
    "Waves,Handlingofcurrent.md",
    "Waves,Breakingwaves.md",
    "Waves,Physicallyimplausiblesolutions.md",
    "Waves,Seabedeffects.md",
    "Environment,Wavedata.md",
  ]
related_entities:
  [
    "../entities/Environment.md",
  ]
related_concepts:
  [
    "wave-spectra.md",
    "current-modeling.md",
    "seabed-modeling.md",
  ]
---
# Wave Theory in OrcaFlex

## What It Is

Wave theory in OrcaFlex is the set of mathematical models that describe the shape, motion, and kinematics of ocean waves. OrcaFlex supports two broad families of wave trains: **regular waves** (periodic, single-period waves modelled by a specific wave theory) and **random waves** (irregular sea states synthesised from a frequency spectrum by linear superposition of many linear Airy wave components). A third option, time history waves, allows user-supplied time series.

For regular waves, OrcaFlex offers four wave theories spanning the full range of water depth and wave steepness conditions encountered in offshore engineering:

- **Airy wave theory** (linear wave theory) -- the simplest model, valid only for very small waves in deep water. It serves as the fundamental building block for random wave superposition.
- **Stokes' 5th order theory** -- a deep water, steep wave theory based on a 5th-order power series expansion. OrcaFlex implements Fenton's (1985) formulation using $kH/2$ as the expansion parameter, which is more accurate than the classic Skjelbreia and Hendrickson (1961) formulation.
- **Dean's stream function theory** -- a numerical Fourier approximation method (Rienecker and Fenton, 1981) that solves for a stream function satisfying Laplace's equation, seabed and free-surface boundary conditions, and Bernoulli's equation. It is the most robust and generally recommended theory.
- **Cnoidal theory** -- a shallow water, long wave theory using Fenton's (1990, 1995) 5th-order stream function representation with Jacobian elliptic functions (cn). It is the counterpart to Stokes' 5th for the opposite end of the depth regime.

## Why It Matters

Choosing the wrong wave theory produces physically implausible results despite mathematical validity. Stokes' 5th misapplied in shallow water can predict wave profiles with multiple crests or horizontal fluid velocities that increase with depth under a crest. Cnoidal theory misapplied in deep water gives meaningless kinematics. The wave kinematics (particle velocities and accelerations) feed directly into Morison's equation for hydrodynamic loading on lines, risers, and slender structures, so errors in wave kinematics propagate directly into structural loads. OrcaFlex issues warnings when it detects obvious anomalies, but not all problems are detectable -- the user bears ultimate responsibility for validating theory choice.

## Where It Applies

Wave theory underpins all analyses involving wave loading: static analysis with mean wave drift, time domain dynamic analysis, and frequency domain dynamic analysis. It affects every object type that experiences wave forces: lines, vessels, 6D buoys, 3D buoys, and turbines. Model objects experience fluid forces in proportion to their submergence (proportion wet).

## How It Works

### Airy Wave Theory

Linear wave theory provides the foundation. The horizontal particle velocity at position $(x,z)$ and time $t$ is:

\begin{equation}
    u = E(z)\ a\ \omega\ \cos(\omega t - \phi - kx)
\end{equation}

where $a$, $\omega$, $\phi$, and $k$ are the wave amplitude, angular frequency, phase lag, and wave number. The scaling factor $E(z)$ is:

\begin{equation}
    E(z) = \frac{\cosh(k(d+z))}{\sinh(kd)}
\end{equation}

with $d$ the mean water depth and $z$ measured positive upwards from the mean water level. For $z \gt 0$, $E(z)$ exceeds 1, amplifying velocities unrealistically above the mean water level. This is addressed by kinematic stretching (see below).

### Dean's Stream Function Theory

The governing equations seek a stream function $\psi(x,z)$ that satisfies:

1. Laplace's equation: $\frac{\partial^2\psi}{\partial x^2} + \frac{\partial^2\psi}{\partial z^2} = 0$ (irrotational flow)
2. Zero at the seabed: $\psi(x,0) = 0$
3. Constant at the free surface $z = \eta(x)$
4. Bernoulli's equation at the free surface

The solution takes the form:

\begin{equation}
    \psi(x,z) = B_0 z + \sum_{j=1}^N B_j\ \frac{\sinh(jkz)}{\cosh(jk)}\ \cos(jkx)
\end{equation}

where $k$ is the wave number and $N$ is the **order** of the stream function. The coefficients $B_j$ and $k$ are found by numerical solution of nonlinear equations. The default order suffices for most waves, but nearly-breaking waves may require experimentation -- if the solution fails to converge, try adjusting the order value.

### Stokes' 5th Order Theory

The wave number $k$ is first computed by solving the nonlinear dispersion relationship with Newton's method. Once $k$ is known, coefficients are calculated and used in power series expansions for the surface profile and kinematics. Truncation of all terms beyond 5th order makes this theory invalid for long waves in shallow water -- it is essentially a deep water, steep wave theory.

### Cnoidal Theory

Uses a 5th-order stream function representation with the Jacobian elliptic function cn, parameterised by $m$ that controls how cusped the function is ($m{=}0$ gives cosine; $m{=}1$ gives a solitary wave of infinite length). Long shallow-water waves have $m$ close to 1. The solution method first determines $m$ from an implicit dispersion relationship using the bisection method (Newton's method fails due to singular behaviour at $m{=}1$), then applies the Iwagaki approximation (taking $m{=}1$ everywhere except as the argument of elliptic functions).

### Selecting a Wave Theory: The Ursell Number

The Ursell number is the key discriminant:

\begin{equation}
    U = \frac{H L^2}{d^3}
\end{equation}

where $H$ is wave height, $L$ is wavelength, and $d$ is the nominal depth.

| Ursell number | Recommended wave theory |
|---|---|
| $\ll 40$ | Dean or Stokes' 5th |
| $\approx 40$ | Dean |
| $\gg 40$ | Dean or cnoidal |

The general recommendation: **Dean's stream function theory will not go far wrong.** As a numerical best-fit method it does not suffer from truncation problems. Always validate Stokes' 5th or cnoidal by comparing against stream function results.

### Particle Kinematics: Apparent vs. Real Acceleration

For Airy wave theory, apparent (Eulerian) and real (Lagrangian) accelerations are effectively equal, so OrcaFlex computes apparent accelerations. For nonlinear wave theories, **real accelerations are always used**. This matters because accelerations enter Morison's equation to compute pressure gradients -- apparent acceleration alone can give misleading results (as demonstrated by the Venturi tube example from Tucker 1991, where zero apparent acceleration coexists with a non-zero pressure gradient).

### Kinematic Stretching

Linear Airy theory does not predict kinematics above the mean water level (since those points are not in the fluid). Kinematic stretching extends the theory above MWL. Applies only to Airy waves and random waves. Three methods:

- **Vertical stretching**: Above MWL ($z \gt 0$), $E(z)$ takes the constant value $E(0)$. Simplest method.
- **Wheeler stretching**: Compresses the water column linearly by replacing $z$ with $z' = d\ \frac{d+z}{d+\zeta} - d$, where $\zeta$ is the instantaneous water surface elevation.
- **Extrapolation stretching**: Linearly extrapolates the tangent to $E(z)$ at MWL, capping $z$ at $\zeta$. Warning: can introduce small discontinuities for objects straddling MWL, mitigated by finer object discretisation.

### Wave-Current Interaction

Nonlinear wave theories only account for a uniform Eulerian current. OrcaFlex adopts a compromise: analyse the wave assuming the current speed at the mean water level in the wave direction, $c_\textrm{mwl}$, then add the general current profile by superposition after subtracting the uniform current used in the wave theory:

\begin{equation}
    \vec{v}(\vec{x}, t) = \vec{v}_\mathrm{w}(\vec{x}, t; c_\textrm{mwl}) - c_\textrm{mwl} \hat{\vec{w}} + \vec{c}(\vec{x}, t)
\end{equation}

During the build-up period, ramping factors are incorporated.

### Seabed Effects

All wave theories use the **nominal depth**. For non-horizontal seabeds, choose a nominal depth appropriate for the most wave-sensitive part of the model. Wave kinematics below the wave reference depth ($z \lt -d$) are truncated to the kinematics at $(x,y,-d)$.

### Breaking Wave Criterion

OrcaFlex reports a warning when the specified wave height exceeds the Miche breaking criterion:

\begin{equation}
    H_\mathrm{B} = \frac{0.88}{k}\ \tanh(0.89 k d)
\end{equation}

where $k$ is the Airy wave number. All regular wave theories are suspect for breaking or near-breaking waves.

## Key Parameters & Tradeoffs

| Parameter | Effect | Guidance |
|-----------|--------|----------|
| Wave theory choice | Determines the kinematic model | Use Dean for robustness; Stokes' 5th for deep water speed; cnoidal only for verified shallow-water long waves |
| Stream function order $N$ | Controls Fourier approximation accuracy | Default suffices for most waves; increase for near-breaking waves if convergence fails |
| Kinematic stretching method | Affects fluid velocities above MWL | Wheeler and extrapolation are more realistic than vertical for deep water structures |
| Nominal depth | Controls wave theory reference depth | Choose for the most wave-sensitive part of the model when seabed is non-horizontal |

## Limitations & Assumptions

- All regular wave theories are **suspect for breaking or near-breaking waves**. Stream function theory may have convergence problems for nearly-breaking waves.
- Stokes' 5th order is inherently limited by **truncation of terms beyond 5th order**. For long waves in shallow water, discarded terms become significant.
- Cnoidal theory assumes **long shallow-water waves** ($m$ close to 1). It is inapplicable to deep water.
- Airy wave theory assumes **very small waves** -- it is a 1st-order Stokes' theory.
- Wave-current interaction assumes only a **uniform Eulerian current** in the wave theory itself; the general current profile is superimposed as a compromise.
- OrcaFlex **cannot automatically determine if a theory has been misapplied** -- warnings are given for obvious abuses, but users must validate by comparing against stream function theory.
- For non-horizontal seabeds, the single nominal depth is an approximation.
- **Physically implausible solutions** (multiple crests, velocity inversion with depth) can result from misapplied theories. Stokes' 5th can produce wave profiles with inflection points other than at crest and trough -- OrcaFlex cannot detect all such anomalies.

## Related

- [[wave-spectra.md]] -- Random wave synthesis from frequency spectra
- [[current-modeling.md]] -- Current profile definition and wave-current interaction
- [[seabed-modeling.md]] -- Seabed shape definition and the nominal depth concept
- [[../entities/Environment.md]] -- The Environment object where wave types and parameters are set
