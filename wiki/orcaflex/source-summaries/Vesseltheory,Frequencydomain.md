---
title: "Vessel theory: Frequency domain"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseltheory,Frequencydomain.htm"
toc_path: "Theory|Vessel theory"
source_hash: "196df26f5886eaefb70d7093d83819925f450803.html"
topics: ["theory", "vessel", "frequency-domain", "wave-drift", "QTF", "added-mass", "damping"]
entities_referenced: ["Vessel"]
concepts_referenced: ["frequency-domain", "wave-drift-load", "wave-drift-damping", "frequency-dependent-added-mass", "Newman-approximation", "OCIMF", "linearisation"]
related_pages: ["orcflex/source-summaries/Vesseltheory,Wavedriftandsumfrequencyloads.md", "orcflex/source-summaries/Vesseltheory,Impulseresponseandconvolution.md", "orcflex/source-summaries/Vesseltheory,Currentandwindloads.md", "orcflex/source-summaries/Dynamicanalysis,Frequencydomainsolution.md"]
last_ingested: "2026-05-05"
---
# Vessel theory: Frequency domain

## Summary
Covers the frequency domain treatment of vessel loads: wave drift load process (2nd order) using Newman's approximation, wave drift damping (frequency-independent via Molin and frequency-dependent matrix), frequency-dependent added mass and damping via Kramers-Kronig relations, and linearisation of OCIMF current/wind loads.

## Key Content

### Wave drift load process
For low-frequency analysis, the wave drift load cross-spectral density matrix at drift frequency $\mu$ in multi-directional seas:

\begin{equation}
L_{ij}(\mu) = 8 \sum_m \sum_n \int_{-\infty}^\infty c(i,j)\ Q_i(\beta_m,\beta_n, f+\mu,f)\  Q_j(\beta_m,\beta_n, f+\mu,f)\ S_m(f+\mu)\ S_n(f)\,\mathrm{d} f
\end{equation}

Where $Q_i$ is the QTF calculated from diagonal QTF data by Newman's approximation (geometric mean), $S_m(f)$ is the wave elevation spectrum in direction $\beta_m$.

For multiple vessels, the scaling factor $c(i,j)$ becomes complex for different vessels:
\begin{equation}
c(i,j) =
    \begin{cases}
    1, & \text{same vessel} \\
    \exp\left\{-\mathrm{i} \left(\vec{k}_m(f+\mu)-\vec{k}_n(f)\right) \left(\vec{x}_\mathrm{A}-\vec{x}_\mathrm{B}\right)\right\}, & \text{different vessels A and B.}
    \end{cases}
\end{equation}

The integral is evaluated numerically with composite Simpson's rule. Eigen decomposition splits the cross-spectral density matrix into N independent processes, each solved separately. Total solution count = $(N \times \text{number of drift frequencies}) + (\text{wind component frequencies})$.

> **Note:** Only Newman's approximation QTF data is supported in the frequency domain; full QTF method is not.

### Wave drift damping

**Frequency-independent** damping matrix (Molin method):
\begin{equation}
C_{ij} = \sum_m \int_{-\infty}^\infty 2\ D_{ij}(\beta_m,f)\ S_m(f)\,\mathrm{d}f
\end{equation}

**Frequency-dependent** damping matrix $\mathbf{D}(\beta,f)$:
\begin{equation}
\begin{aligned}
    D_{11} &= \left[ \cos\beta \cdot d_\mathrm{L} + \sin\beta \cdot d_\mathrm{T} \right] Q_{\mathrm{d}1}(\beta_\mathrm{e},f_\mathrm{e}) \\
    D_{12} &= \left[ \sin\beta \cdot d_\mathrm{L} - \cos\beta \cdot d_\mathrm{T} \right] Q_{\mathrm{d}1}(\beta_\mathrm{e},f_\mathrm{e}) \\
    D_{21} &= \left[ \cos\beta \cdot d_\mathrm{L} + \sin\beta \cdot d_\mathrm{T} \right] Q_{\mathrm{d}2}(\beta_\mathrm{e},f_\mathrm{e}) \\
    D_{22} &= \left[ \sin\beta \cdot d_\mathrm{L} - \cos\beta \cdot d_\mathrm{T} \right] Q_{\mathrm{d}2}(\beta_\mathrm{e},f_\mathrm{e})
\end{aligned}
\end{equation}

Where $d_\mathrm{L}$ and $d_\mathrm{T}$ involve the encounter factor, wave phase/group velocities, and their derivatives. Wave drift damping is only applied at low frequency in surge ($i{=}1$) and sway ($i{=}2$).

### Frequency-dependent added mass and damping
Applied directly in the frequency domain via pointwise product:
\begin{equation}
\left[-(2\pi f)^2 \mathbf{A}(f) + \mathrm{i}2\pi f \mathbf{B}(f)\right] \vec{x}(f)
\end{equation}

**Damping interpolation:**
- Linear between given frequencies
- Below lowest: decays linearly to zero at zero frequency
- Above highest: decays as $f^{-3}$ to zero at infinite frequency

**Added mass interpolation:**
- Linear between given frequencies
- Outside range: calculated from damping via Kramers-Kronig relations

> **Note:** Data should ideally cover the full analysis frequency range. Extrapolation quality depends on damping data quality and range.

### Current and wind load linearisation
OCIMF current/wind loads are linearised using the tangent damping (Jacobian) at the static state, rather than equivalent linearisation. Applied at low frequencies only.

> **Note:** Tangent damping works well for high mean flow speeds (wind). For low flow speeds (current), damping can be underestimated; at zero mean flow, there is no damping contribution from OCIMF loads.

Yaw rate drag has no directional dependence and is linearised using equivalent linearisation.

## Cross-References
- [[Vesseltheory,Wavedriftandsumfrequencyloads.md|Wave drift and sum frequency loads]] — time domain QTF and drift damping theory
- [[Vesseltheory,Impulseresponseandconvolution.md|Impulse response and convolution]] — time domain implementation of frequency-dependent data
- [[Vesseltheory,Currentandwindloads.md|Current and wind loads]] — OCIMF load model
- [[Dynamicanalysis,Frequencydomainsolution.md|Frequency domain solution]] — solution method
