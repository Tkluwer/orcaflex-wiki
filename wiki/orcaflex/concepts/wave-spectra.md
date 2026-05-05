---
title: "Wave Spectra"
product: "OrcaFlex"
type: concept
topics: [wave spectra, random waves, JONSWAP, ISSC, Bretschneider, Pierson-Moskowitz, Ochi-Hubble, Torsethaugen, Gaussian swell, spectral discretisation, directional spreading, random seed, design wave, spectral moments]
source_pages:
  [
    "Wavetheory.md",
    "Waves,Wavespectra.md",
    "Environment,Wavedata.md",
    "Environment,Dataforrandomwaves.md",
    "Environment,DataforJONSWAPandISSCspectra.md",
    "Environment,DataforOchi-Hubblespectrum.md",
    "Environment,DataforTorsethaugenspectrum.md",
    "Environment,DataforGaussianswellspectrum.md",
    "Environment,Dataforuserdefinedwavespectrum.md",
    "Environment,Settinguparandomsea.md",
  ]
related_entities:
  [
    "../entities/Environment.md",
  ]
related_concepts:
  [
    "wave-theory.md",
    "current-modeling.md",
  ]
---
# Wave Spectra

## What It Is

A wave spectrum $S(f)$ describes the distribution of wave energy across frequency for an irregular (random) sea state. In OrcaFlex, a random wave train is constructed by linear superposition of many linear Airy wave components, each a regular sine wave with its own amplitude, frequency, and phase. The amplitudes are derived from the chosen spectrum by spectral discretisation, and the phases are assigned pseudo-randomly. This approach -- known as the random phase method -- generates a realistic irregular wave elevation time history that can be used to drive time domain or frequency domain dynamic analysis.

OrcaFlex offers five built-in frequency spectrum types plus a user-defined option:

- **ISSC** (also called Bretschneider or modified Pierson-Moskowitz) -- a two-parameter spectrum for fully-developed open ocean seas
- **JONSWAP** -- a peak-enhanced variant of ISSC, commonly used for the North Sea
- **Gaussian swell** -- a narrow-band spectrum for long-period swell seas
- **Ochi-Hubble** -- a six-parameter double-peaked spectrum combining swell and wind sea
- **Torsethaugen** -- a two-parameter double-peaked spectrum specifically developed for North Sea conditions
- **User-defined spectrum** -- an arbitrary table of $(f, S(f))$ pairs

## Why It Matters

The choice of wave spectrum and discretisation parameters directly determines the wave loading time history that drives structural response in dynamic analysis. An inadequate number of components or poor discretisation method can produce unrealistic wave realisations with artificial repeat periods shorter than the simulation duration, invalidating results. The directional spreading spectrum controls how wave energy is distributed across directions, which affects the spatial coherence of loading on multi-leg structures and the yaw response of vessels. Understanding spectral discretisation is critical for selecting an appropriate design wave from a random sea.

## Where It Applies

Random waves are used whenever irregular sea states must be modelled -- this includes time domain dynamic analysis, frequency domain dynamic analysis, and the computation of mean wave drift loads during static analysis. Multiple wave trains can be defined and superposed to model crossing seas (e.g., locally generated wind waves from one direction plus distant swell from another). Each wave train has its own spectrum, principal direction, and independent spatial and time origins.

## How It Works

### ISSC Spectrum

The simplest two-parameter spectrum, defined by significant wave height $H_\mathrm{s}$ and peak frequency $f_\mathrm{m}$:

\begin{equation}
    S(f) =
    \frac{5}{16}H_\mathrm{s}^2\ f_\mathrm{m}^4\ f^{-5}\ \exp\left\{ -\frac{5}{4}\left( \frac{f}{f_\mathrm{m}} \right)^{-4}\right\}
\end{equation}

### JONSWAP Spectrum

Extends the ISSC form with a peak enhancement factor $\gamma$:

\begin{equation}
    S(f) = \frac{\alpha g^2}{16\pi^4}\ f^{-5}\
        \exp\left\{ -\frac{5}{4}\left( \frac{f}{f_\mathrm{m}} \right)^{-4}\right\} \gamma^b
\end{equation}

where

\begin{align}
    b &= \exp\left\{ -\frac{1}{2\sigma^2}\left( \frac{f}{f_\mathrm{m}}-1 \right)^2 \right\} \\
    \sigma &=
        \begin{cases}
            \sigma_1 \quad &\text{for $f\le f_\mathrm{m}$} \\
            \sigma_2 \quad &\text{for $f\gt f_\mathrm{m}$} \\
        \end{cases}
\end{align}

Three specification modes are available: **automatic** (OrcaFlex calculates all parameters from $H_s$ and $T_z$), **partially specified** ($H_s$, one of $\{T_z, T_p, f_m\}$, and $\gamma$), and **fully specified** (all parameters entered explicitly). For North Sea applications, $\gamma = 3.3$ is common. Note that a JONSWAP spectrum with $\gamma = 1.0$ is identical to the ISSC spectrum with the same $H_s$ and $T_z$.

### Gaussian Swell Spectrum

Based on the normal probability density function, suitable for long-period swell:

\begin{equation}
    S(f) = \left( \frac{H_\mathrm{s}}{4} \right) ^2\ \frac{1}{\sigma\sqrt{2\pi}}\
        \exp\left\{ -\frac{(f-f_\mathrm{m})^2}{2\sigma^2} \right\}
\end{equation}

### Ochi-Hubble Spectrum

A sum of two component spectra, each parameterised by $H_{\mathrm{s}j}$, $f_{\mathrm{m}j}$, and $\lambda_j$ (shape parameter, controlling how sharply peaked the spectrum is around its modal frequency). The component with the lower frequency peak corresponds to remotely generated swell; the higher frequency peak corresponds to local wind sea. The overall $H_s$ is $H_s = (H_{s1}^2+H_{s2}^2)^{1/2}$. Two modes: **automatic** (OrcaFlex determines the most probable six parameters from $H_s$ alone, based on Table 2b of the Ochi-Hubble paper) or **specified** (all six parameters entered explicitly).

### Torsethaugen Spectrum

A double-peaked spectrum developed specifically for North Sea conditions, defined by only $H_s$ and one of $\{T_p, f_m\}$. The formulation distinguishes between **wind-dominated** seas ($T_p \le T_{pf}$) and **swell-dominated** seas ($T_p \gt T_{pf}$), using different internal parameter derivation for each case. The primary and secondary spectral peak frequencies $f_{m1}$ and $f_{m2}$ are computed internally: $f_{m1} = f_m$ always; for wind-dominated seas $f_{m1} \gt f_{m2}$, for swell-dominated seas $f_{m1} \lt f_{m2}$.

**Important warning for both Ochi-Hubble and Torsethaugen:** These spectra make no allowance for the directionality of swell and wind components. In reality, separate components frequently come from different directions. It is more appropriate to model a bi-directional two-peaked sea state using **two separate OrcaFlex wave trains**, one for the swell component and one for the local wind-generated component.

### User-Defined Spectrum

Specified as a table of $(f, S(f))$ pairs. Frequencies need not be equally spaced; OrcaFlex uses linear interpolation. $S(f)$ is taken as zero outside the table range. The resulting $H_s$ and $T_z$ are calculated from the spectral moments and reported on the data form:

\begin{align}
    H_s &= 4 m_0^{1/2} \\
    T_z &= (m_0/m_2)^{1/2}
\end{align}

where $m_i = \int_0^\infty f^i\ S(f)\,\mathrm{d}f$ is the $i^\mathrm{th}$ spectral moment.

### Spectral Discretisation

Irregular wave trains are constructed from a user-defined number of sinusoidal components. Three frequency discretisation methods are available:

1. **Arithmetic progression**: Components equally spaced in frequency. **Warning:** This leads to a repeat period equal to the reciprocal of the frequency spacing. If shorter than the simulation, results are invalid. Often produces poor discretisation of the spectral peak. Not recommended for general use.
2. **Geometric progression**: The ratio of successive component frequencies is constant. Much longer repeat period than arithmetic progression; for practical purposes, realisations do not repeat.
3. **Equal energy** (the recommended default): Each component represents an equal amount of spectral energy (equal area under the spectrum). Components are selected by partitioning the frequency range $[r_\mathrm{min} f_\mathrm{m}^-, r_\mathrm{max} f_\mathrm{m}^+]$ into $n$ bands of equal spectral energy. To prevent frequency bands from becoming too wide in the spectrum tails, a **maximum component frequency range** $\delta f_\mathrm{max}$ can be specified -- any band wider than this is recursively subdivided, increasing the effective component count.

The **relative frequency range** $[r_\mathrm{min}, r_\mathrm{max}]$ (defaults $0.5$ to $10$) determines the frequency range considered. The default values are usually sufficient.

### Random Seed and Phases

Wave component phases are assigned using a pseudo-random number generator with a user-defined **seed**. The sequence is repeatable -- the same seed always produces the same wave train. This provides controlled randomness: different phasing for the same spectrum is achieved by either shifting the wave time origin or specifying a different seed. Seeds can be user-specified or chosen automatically.

### Directional Spreading

Real seas are not long-crested -- wave energy spreads around the principal direction. OrcaFlex uses a $\cos^n$ spreading function:

\begin{equation}
    S_\mathrm{d}(\theta) = K(n)\ \cos^n(\theta-\theta_\mathrm{p}) \quad
    \text{ for } {-\tfrac\pi2} \leq \theta-\theta_\mathrm{p} \leq \tfrac\pi2
\end{equation}

where $K(n) = \frac{\Gamma\left(\frac{n}{2}+1\right)}{\sqrt{\pi}\Gamma\left(\frac{n}{2}+\frac12\right)}$ is a normalising constant, $n$ is the spreading exponent, and $\theta_\mathrm{p}$ is the principal wave direction. The total spectrum is $S(f,\theta) = S_\mathrm{f}(f)\ S_\mathrm{d}(\theta)$.

The direction range is discretised into the user-specified number of wave directions using an equal energy strategy. For time domain analysis, the same set of frequencies is NOT used for each direction (to avoid unrealistic inter-direction correlations); instead, $n_\mathrm{d} \times n_\mathrm{f}$ frequencies are chosen from the spectrum and randomly distributed across the $n_\mathrm{d}$ directions.

### Autocorrelation

The autocorrelation function measures the correlation of the wave elevation with a time-lagged copy of itself:

\begin{equation}
    \rho(\tau) = \frac{1}{\sigma^2} \sum_i a_i^2 \cos(\omega_i\tau)
\end{equation}

where $a_i$ and $\omega_i$ are the amplitude and angular frequency of the $i^\mathrm{th}$ component, and $\sigma^2$ is the variance of sea surface elevation. For a single wave train (with or without spreading), the wave process is ergodic -- the autocorrelation equals both the ensemble average and the time average. For multiple wave trains, the process is not ergodic; only the ensemble average interpretation holds. The autocorrelation graph is a useful diagnostic tool for checking that the selected discretisation produces a realistic wave process.

### Design Wave Search

OrcaFlex provides preview facilities to find a design wave of specified height and period within a random sea: a profile graph of wave elevation, a table of wave events filtered by height, steepness, or period, and an autocorrelation graph. For ISSC and JONSWAP spectra with constant $\gamma$ (and constant component count and seed), useful scaling rules apply: for constant $T_z$, wave elevation is directly proportional to $H_s$; for constant $H_s$, the time between successive crests at the origin is proportional to $T_z$.

## Key Parameters & Tradeoffs

| Parameter | Effect | Guidance |
|-----------|--------|----------|
| Spectrum type | Defines energy distribution shape | ISSC for open ocean; JONSWAP for North Sea; Gaussian swell for long-period swell; use separate wave trains for bi-directional seas rather than Ochi-Hubble/Torsethaugen |
| Number of components | Controls realism vs. computing cost | Typically 100; more gives greater realism but higher cost |
| Discretisation method | Controls how frequencies are chosen | Use equal energy (default); avoid arithmetic progression |
| Relative frequency range | Determines frequency bandwidth considered | Defaults $[0.5, 10]$ usually sufficient |
| Maximum $\delta f_\mathrm{max}$ | Prevents overly wide component bands | Recommended to set a limit to avoid poor response modelling |
| Spreading exponent $n$ | Controls directional concentration of energy | Higher $n$ = more concentrated around principal direction |
| Random seed | Determines phase assignment | Same seed = reproducible wave train |

## Limitations & Assumptions

- Random waves are constructed by **linear superposition** of linear Airy components -- nonlinear wave-wave interactions are not modelled.
- The Ochi-Hubble and Torsethaugen spectra assume all wave energy propagates in a **single principal direction** -- this is physically unrealistic for bi-modal seas.
- **Arithmetic progression discretisation** can cause invalid results if the repeat period is shorter than the simulation duration.
- The equal energy method can create **overly wide component bands** in the spectrum tails unless $\delta f_\mathrm{max}$ is specified.
- The autocorrelation only includes the **principal linear component** -- higher-order terms from nonlinear regular waves are not accounted for.
- The wave process is **ergodic** only for a single wave train; for multiple wave trains, ensemble and time averages differ.
- Spectral discretisation for directional seas differs between time domain and frequency domain analysis, which can affect **static analysis mean drift loads** even when no waves are active (since the discretisation method determines wave components used for drift calculation).

## Related

- [[wave-theory.md]] -- The underlying linear and nonlinear wave theories that provide wave kinematics
- [[current-modeling.md]] -- Current modelling and wave-current interaction
- [[../entities/Environment.md]] -- The Environment object where wave spectra and parameters are defined
