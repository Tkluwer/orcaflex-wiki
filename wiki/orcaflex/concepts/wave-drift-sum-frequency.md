---
title: "Wave Drift and Sum Frequency Loads"
product: "OrcaFlex"
type: concept
topics: [vessel theory, wave drift, sum frequency, second order loads, QTF, quadratic transfer function, Newman approximation, mean drift, slow drift, wave drift damping, Aranha, Molin, QTF modification, common second order loads, ringing]
source_pages:
  - "../source-summaries/Vesseltheory,Wavedriftandsumfrequencyloads.md"
  - "../source-summaries/Vesseltheory,Framesofreference.md"
related_entities:
  - "../entities/Vessel.md"
  - "../entities/VesselType.md"
related_concepts:
  - "vessel-RAOs.md"
  - "vessel-frames-of-reference.md"
  - "vessel-impulse-response.md"
---
# Wave Drift and Sum Frequency Loads

## What It Is

Second-order wave loads are nonlinear hydrodynamic forces quadratic in wave amplitude, arising from interactions between *pairs* of wave components in a sea state. They divide into two categories:

- **Wave drift loads** (difference-frequency): the contribution from a wave pair with frequencies $\omega_i$ and $\omega_j$ has frequency $\omega_i - \omega_j$. Pairs of equal frequency ($i=j$) produce constant **mean wave drift loads** causing a static offset of the vessel. Pairs with nearby frequencies produce slowly varying (low-frequency) drift loads that can excite **slow drift oscillations** of moored vessels at their natural surge/sway periods. Pairs farther apart in frequency produce higher-frequency contributions, generally less important due to vessel inertia.

- **Sum frequency loads**: the contribution from a pair has frequency $\omega_i + \omega_j$, which can be significantly higher than typical wave frequencies. These are important for systems like tension leg platforms (TLPs), where they can excite high-frequency natural modes called **ringing**.

Both are computed from **quadratic transfer functions (QTFs)** -- the second-order analogue of first-order RAOs. While an RAO maps one wave component to one load contribution, a QTF maps each *pair* of wave components to their joint contribution.

## Why It Matters

For moored floating structures, wave drift loads are often the dominant excitation of horizontal (surge, sway, yaw) low-frequency resonance. The slowly varying drift load -- not the first-order wave-frequency loads -- drives the largest-amplitude low-frequency motions, which in turn govern mooring line extreme tensions and fatigue. Neglecting wave drift in a mooring analysis can produce dangerously non-conservative results.

Sum frequency loads matter for vertically restrained structures (TLPs, tethered buoys) where high-frequency vertical resonance (heave, roll, pitch ringing) can drive fatigue in tendons and risers.

The choice between **full QTFs** and **Newman's approximation** involves a major tradeoff between accuracy and computational cost: full QTFs require double summation over all wave component pairs (cost proportional to $n^2$), while Newman's approximation reduces this to a single summation ($O(n)$). The analyst must judge whether the approximation is acceptable for the sea state, water depth, and directionality at hand.

## Where It Applies

Second-order wave loads apply to vessels whenever:
- The vessel included effects specify "wave drift load (2nd order)" and/or "sum frequency load (2nd order)".
- The vessel type has QTF data defined.
- The sea state contains multiple wave components (a single regular wave produces only the mean drift load, not the slowly varying part).

The mean drift load is included in both static and dynamic analyses. All other second-order contributions (slowly varying drift and sum frequency) are time-varying and included only in dynamic analysis when the corresponding included effect is enabled.

## How It Works

### QTF Definition

Consider a sea state with $n$ wave components. Component $i$ has relative heading $\beta_i$, amplitude $a_i$, angular frequency $\omega_i$, and phase lag $\phi_i$ at the vessel's QTF origin at $t=0$.

The wave drift QTF $\mathbf{Q}_\mathrm{d}(\beta_1,\beta_2,\tau_1,\tau_2)$ and sum frequency QTF $\mathbf{Q}_\mathrm{s}(\beta_1,\beta_2,\tau_1,\tau_2)$ are complex-valued functions of the two components' directions and periods. The second-order loads are double sums over all component pairs:

\begin{align}
\text{Wave drift load} &= \sum_{i=1}^n \sum_{j=1}^n \Re \left\{
\mathbf{Q}_\mathrm{d}(\beta_i,\beta_j,\tau_i,\tau_j)\ a_i\ a_j\ \exp[ \mathrm{i}(\omega_i-\omega_j)t - (\phi_i-\phi_j) ]
\right\} \\
\text{Sum frequency load} &= \sum_{i=1}^n \sum_{j=1}^n \Re \left\{
\mathbf{Q}_\mathrm{s}(\beta_i,\beta_j,\tau_i,\tau_j)\ a_i\ a_j\ \exp[ \mathrm{i}(\omega_i+\omega_j)t - (\phi_i+\phi_j) ]
\right\}
\end{align}

For the full QTF method, the complex QTF is expressed in terms of its amplitude $a_\mathrm{d}$ (or $a_\mathrm{s}$) and phase lag $\phi_\mathrm{d}$ (or $\phi_\mathrm{s}$):

\begin{equation}
\mathbf{Q}_\mathrm{d}(\beta_1,\beta_2,\tau_1,\tau_2) = a_\mathrm{d}(\beta_1,\beta_2,\tau_1,\tau_2)\ \exp[ -\mathrm{i}\phi_\mathrm{d}(\beta_1,\beta_2,\tau_1,\tau_2) ]
\end{equation}

The phase lag is measured relative to the difference-frequency crest (for drift) or the sum-frequency crest (for sum).

### Newman's Approximation

When full QTF data are unavailable, or when the $O(n^2)$ computational cost is prohibitive, OrcaFlex offers **Newman's approximation** (Newman 1974) for wave drift loads. Only the diagonal QTF values $\mathbf{Q}_\mathrm{diag}(\beta,\tau) = \mathbf{Q}_\mathrm{d}(\beta,\beta,\tau,\tau)$ -- which represent the mean drift load -- are required as input. These diagonal values are real-valued (a signed magnitude: positive for in-phase, negative for out-of-phase), and phase conventions do not apply.

OrcaFlex uses the geometric-mean variant developed by Standing, Brendling and Wilson:

\begin{equation}
\mathbf{Q}_\mathrm{d}(\beta_1,\beta_2,\tau_1,\tau_2) = \begin{cases}
\operatorname{sgn}(\mathbf{Q}_\mathrm{diag}(\beta_1,\tau_1))\ \lvert\mathbf{Q}_\mathrm{diag}(\beta_1,\tau_1)\ \mathbf{Q}_\mathrm{diag}(\beta_2,\tau_2)\rvert^{1/2}
&\text{if signs agree} \\
0 &\text{if signs differ}
\end{cases}
\end{equation}

The double summation then simplifies to the square of a single sum, reducing computation from $O(n^2)$ to $O(n)$.

There is **no** Newman equivalent for sum frequency loads; full QTF data are always required.

### Wave Drift Damping

When both "wave drift load" and "wave drift damping" are included, OrcaFlex applies encounter effects following Molin's extension of Aranha's deep-water analysis to all water depths. The vessel's low-frequency velocity relative to the current modifies the effective QTF values through three mechanisms:

- **Aranha scaling factor** $A_\mathrm{e} = 1 + \left( \omega \frac{\partial\alpha}{\partial\omega} - 2 \right) \frac{U_\mathrm{L}}{C_\mathrm{g}}$: scales the QTF magnitude
- **Encounter heading** $\beta_\mathrm{e} = \beta + \frac{U_\mathrm{T}}{C_\mathrm{g}}$: corrects wave direction for vessel velocity transverse to the wave
- **Encounter frequency** $\omega_\mathrm{e} = \omega\left( 1 - \frac{U_\mathrm{L}}{C_\mathrm{p}} \right)$: corrects frequency for vessel velocity along the wave

where $C_\mathrm{p}$ is phase velocity, $C_\mathrm{g}$ is group velocity, $U_\mathrm{L}$ and $U_\mathrm{T}$ are the longitudinal and transverse components of the vessel's low-frequency velocity relative to current, and $k$ is the wave number. For deep water these simplify to $A_\mathrm{e} = 1 - \frac{4\omega}{g}U_\mathrm{L}$, $\beta_\mathrm{e} = \beta + \frac{2\omega}{g}U_\mathrm{T}$, and $\omega_\mathrm{e} = \omega - \frac{\omega^2}{g}U_\mathrm{L}$.

With the Newman method, OrcaFlex modifies the diagonal QTFs before applying the approximation. With full QTFs, the geometric mean of the two components' Aranha factors scales the off-diagonal QTF.

Wave drift damping is applied only to surge and sway (not heave, roll, pitch, or yaw) and only to the wave drift load (not sum frequency).

### QTF Interpolation and Extrapolation

OrcaFlex uses complex-valued linear interpolation in the four-dimensional space of $(\beta_1,\beta_2,\tau_1,\tau_2)$. The default long-period limiting value is $Q=0$ (theoretically correct for a free-floating body). At the short-period end, data are truncated: if no $\tau=0$ value is given, the limit equals the value at the shortest period in the data. For periods beyond the longest finite data period, interpolation is linear in *frequency* (not period), converging to zero at infinite period.

### Common Second Order Loads and QTF Modification

When diffraction analysis data are applied in the time domain using unfiltered frames (QTF modification calculation mode), the application of first-order loads to a vessel undergoing wave-frequency motion generates spurious second-order contributions already present in the QTF data. OrcaFlex subtracts these **common second order loads** from the input QTF data before simulation, ensuring they are not double-counted.

This subtraction requires vessel displacement RAOs. If no displacement RAO data are available, no modification is made and double-counting may occur. The filtering calculation mode avoids this issue altogether by using filtered heading frames, making QTF modification unnecessary.

### Performance: Full QTFs vs. Newman

The computational cost of full QTFs scales as $O(n^2)$ with the number of wave components $n$; Newman's approximation scales as $O(n)$. However, in most simulations the vessel calculation is not the dominant cost -- line dynamics typically dominate run time. The only reliable way to assess the performance impact is to run trial simulations with both methods. This is straightforward: enter a small amount of dummy full QTF data (arbitrary but small non-zero values) to test runtime before committing to obtaining the full QTF dataset.

## Key Parameters & Tradeoffs

**QTF specification method** (wave drift only): Newman's approximation vs. full QTFs. Newman is simpler and faster but degrades in shallow water and spread-wave conditions. Full QTFs are more accurate but require extensive data and are computationally heavier.

**Wave drift damping**: Included or excluded. Drift damping reduces slow-drift motion amplitudes, which can be critical for mooring design. However, the Aranha scaling factor becomes unphysical when vessel velocity exceeds a quarter of the wave crest speed. OrcaFlex clamps the scaling factor to be non-negative, preventing load reversal.

**QTF modification vs. filtering calculation mode**: QTF modification allows more nonlinearity in the first-order load application but requires careful QTF preprocessing. Filtering avoids the double-counting problem entirely but applies diffraction loads in a more linearised frame.

## Limitations & Assumptions

- **Newman approximation**: Assumes near-diagonal QTF continuity and narrow wave directionality. Breaks down in shallow water (where second-order interactions in the wave field are larger) and with significant directional spread (where far-from-diagonal QTF values at close periods contribute to low-frequency drift).
- **Wave drift damping**: Assumes vessel velocity is small compared to wave phase speed. OrcaFlex issues a warning when a significant proportion of wave energy triggers the Aranha factor clamp.
- **QTF extrapolation**: The default zero-QTF limit at long periods is only valid for free-floating vessels. Firmly moored vessels may have non-zero limits.
- **Sum frequency**: There is no simplified equivalent to Newman's approximation; full QTF data are mandatory.
- **Second-order theory**: The quadratic load formulation is itself a perturbation expansion truncated at second order. Third- and higher-order effects (including secondary load cycle effects, ringing transient behaviour, and springing) are not modelled.

## Related

- [[../entities/Vessel.md]] -- the vessel object experiencing second-order loads
- [[../entities/VesselType.md]] -- the vessel type data defining QTF tables
- [[vessel-RAOs.md]] -- first-order RAOs; QTFs are their second-order generalisation
- [[vessel-frames-of-reference.md]] -- QTF origin, low-frequency frames, and the filtering vs. QTF modification distinction
- [[vessel-impulse-response.md]] -- time-domain convolution method for added mass and damping
