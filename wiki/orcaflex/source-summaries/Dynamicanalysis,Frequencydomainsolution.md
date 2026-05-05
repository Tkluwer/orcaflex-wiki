---
title: "Dynamic analysis: Frequency domain solution"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Dynamicanalysis,Frequencydomainsolution.htm"
toc_path: "Theory|Dynamic analysis"
source_hash: "5633c7ee579e98d179e6515c81f1e24d7936d42a.html"
topics: ["dynamics", "frequency-domain", "linearisation", "drag", "stochastic", "transfer-functions", "equivalent-linearisation", "MMSE"]
entities_referenced: ["Vessel", "Line", "6DBuoy", "3DBuoy", "SparBuoy"]
concepts_referenced: ["frequency-domain-analysis", "linearisation", "equivalent-linearisation", "drag-linearisation", "friction-linearisation", "transfer-functions", "wave-frequency", "low-frequency", "stochastic-processes", "spectral-statistics", "MMSE", "convergence"]
related_pages: ["Dynamicanalysis.md", "Generaldata,Frequencydomain.md", "Waves,Wavespectra.md", "Vesseltheory,Frequencydomain.md", "Wavetheory.md", "Frictiontheory.md"]
last_ingested: "2026-05-05"
---
# Dynamic analysis: Frequency domain solution

## Summary
This page provides the full theoretical treatment of OrcaFlex's frequency domain dynamic solver. It covers the solution method for both wave frequency and low frequency response, including the derivation of linear transfer functions that map environmental processes (wave elevation, wind velocity) through load and response to results. The page gives detailed treatment of the linearisation of nonlinear effects -- particularly friction and drag -- using equivalent linearisation (MMSE method), iterative convergence procedures, results processing, and statistical outputs (spectral moments, standard deviation, zero-crossing periods, bandwidth, MPM). It also covers combined linearisation for coupled wave/low frequency solves and a brief section on regular wave analysis.

## Key Content

### Solver overview
The frequency domain solver solves for dynamic response at either **wave frequency** or **low frequency**, as determined by user-specified solution frequencies.

**Wave frequency** response is the system subject to *first order* dynamic loading associated with the wave elevation stochastic process. Wave elevation spectra define the process; unlike the time domain, these are not used to synthesise a particular realisation but to solve for the wave frequency response process by applying a series of linear mappings to the wave elevation process.

**Low frequency** response is the system subject to both *second order* wave drift dynamic loading and wind dynamic loading. Wind component frequencies are solved similarly to wave frequency (linear mappings to the wind velocity process). For wave drift frequencies, the calculation is more complex due to the second order nature; wave drift load processes must be calculated from wave spectra and vessel QTF data (vessels are the only objects which respond to wave drift frequencies).

Input and output are stochastic: the result process describes the statistics over the whole *ensemble* of realisations, i.e. over all possible synthesised wave and wind realisations.

### Solution method

The wave frequency solution applies linear mappings to the wave elevation stochastic process:

1. A discretised scalar-valued wave elevation process, $\eta(f_n)$, is calculated from the wave elevation spectrum $S_{\eta\eta}(f_n)$, using the same discretisation methods as in the time domain. The wave elevation associated with the $n$th wave component, over the frequency band $df_n$ centred at $f_n$, is:
   \begin{equation}
       \eta(f_n) = \left\{ S_{\eta\eta}(f_n)\,df_n \right\}^{1/2}
   \end{equation}

2. A complex vector-valued linear transfer function, $\vec{\lambda}(f_n)$, maps $\eta(f_n)$ to the load process on the free DOFs of the system, $\vec{l}(f_n)$:
   \begin{equation}
       \vec{l}(f_n) = \vec{\lambda}(f_n)\,\eta(f_n)
   \end{equation}
   This uses linear Airy wave theory to map wave elevation to wave velocity/acceleration at object positions, combined with object properties (added mass, linear damping, viscous drag, RAOs etc.).

3. A complex matrix-valued linear transfer function, $\mat{X}(f_n)$, maps the load process to the response process:
   \begin{equation}
       \vec{x}(f_n) = \mat{X}(f_n)\,\vec{l}(f_n)
   \end{equation}
   where
   \begin{equation}
       \mat{X}(f_n) =  \left\{
           -\left(2\pi f_n\right)^2\mat{M} + \mathrm{i}2\pi f_n \mat{C} + \mat{K}
       \right\}^{-1}
   \end{equation}
   Here $\mat{M}$ is the system inertia matrix, $\mat{C}$ is the system damping matrix, and $\mat{K}$ is the system stiffness matrix.

4. The response process is then:
   \begin{equation}
       \vec{x}(f_n) =  \mat{X}(f_n)\,\vec{\lambda}(f_n)\,\eta(f_n)
   \end{equation}

### Linearisation

Neither the wave elevation-loading relation $\vec{\lambda}$ nor the loading-response relation $\mat{X}$ is generally linear; they must be linearised. The linearised form is obtained from the Jacobian matrix of the relationship, evaluated with the model in the static state. Exceptions are friction and drag.

#### Friction linearisation
Two cases: seabed friction on nodes, and all other friction.

For **seabed friction on nodes**: linearised using tangent stiffness where possible. However if a node is slipping after static analysis (deflection exceeds critical deflection $D_\mathrm{crit}$), the tangent stiffness is not well-defined. In frequency domain analysis, OrcaFlex linearises assuming nodes are always on the pre-slip part of the curve -- restrained by a linear spring of stiffness $k_s a$ (seabed shear stiffness times node contact area) acting in the plane of the seabed.

For **other friction** (not nodes-on-seabed): friction is not active in statics. The friction target positions are defined by static positions, so tangent stiffness is well defined (given by the linear pre-slip part of the friction curve).

#### Drag linearisation (equivalent linearisation)
Hydrodynamic drag models are nonlinear in relative velocity $\vec{v}$ ($\vec{f} \propto \vec{v} |\vec{v}|$) and must be linearised. Because drag often contributes significantly to loading and damping, and the Jacobian yields a poor linearisation, a special approach called **equivalent linearisation** is used. This linearises drag models for: line drag, lumped buoy drag, spar buoy and towed fish drag, 3D buoy drag, Morison elements, vessel other damping, and vessel yaw rate drag.

The method minimises the **mean square error** (MMSE method, after Langley and Leira). The nonlinear model $\vec{f} \propto \vec{v} |\vec{v}|$ is replaced with a linear model $\vec{f} \propto \mat{L}_1 \vec{v}$, where $\mat{L}_1$ minimises the mean square of the error $\vec{\epsilon} = \mat{L}_1 \vec{v} - \vec{v} |\vec{v}|$:

\begin{equation}
    \mat{L}_1 = \mat{\Sigma}_\mathrm{v}^{-1} \E\left[|\vec{v}| \vec{v} \vec{v}^T \right]
\end{equation}

where $\mat{\Sigma}_\mathrm{v}$ is the relative velocity covariance matrix. Expectations are evaluated assuming multivariate normal distribution of relative velocity components, using Gauss-Hermite quadrature.

Since $\mat{L}_1$ depends on the response velocity (through the covariance matrix), and vice versa, an iterative procedure is used for pure wave or low frequency solution:

1. Estimate $\mat{L}_1$, assuming zero response or displacement RAO motion as initial guess
2. Solve for the response process using current $\mat{L}_1$
3. Update $\mat{L}_1$ using latest response process
4. Repeat from step 2 until convergence criteria met or maximum iterations reached

#### Combined linearisation
For **combined linearisation**, an initial *wave* frequency solve is conducted first, followed by a *low* frequency solve. In the low frequency solve:

1. Estimate $\mat{L}_1$ with pre-calculated *wave* frequency response as initial guess
2. Solve for *low* frequency response using current $\mat{L}_1$
3. Update $\mat{L}_1$ using latest *low* frequency response plus pre-calculated *wave* frequency response
4. Repeat until convergence or max iterations

This accounts for coupling across response frequencies from the quadratic nature of drag. An implicit assumption is that low frequency motion does not significantly influence wave frequency response (reasonable because wave frequency velocities are generally much larger).

The MMSE method provides a **frame-invariant** linearisation scheme: not dependent on arbitrary choice of object's local axes directions.

In the presence of steady current, the mean drag load is not necessarily equal to the static drag load. At present, this effect is **not** included by the frequency domain solver.

### Convergence criteria

The solution is deemed converged if the relative error in the linear drag transfer function's matrix norm between current and previous iteration is less than the user-specified tolerance $\textit{tol}$:

\begin{equation} \label{Convergence}
    \abs\big( \lVert\mat{L}_1\rVert - \lVert\mat{L}_1^\textrm{prev}\rVert \big) \lt
        \max\big\{ \lVert\mat{L}_1\rVert,\ \lVert\mat{L}_1^\textrm{prev}\rVert \big\} . \textit{tol}
\end{equation}

This inequality must be satisfied for all linear drag transfer functions, across all model objects, for convergence.

### Results

#### Results process
To produce any frequency domain result, OrcaFlex first calculates the result process $r(f_n)$ by applying a complex linear transfer function $\vec{\rho}(f_n)$ that maps the response process $\vec{x}(f_n)$ to the result:

\begin{equation}
    r(f_n) = \vec{\rho}(f_n)^T\,\vec{x}(f_n)
\end{equation}

Results are limited to those for which a good linear mapping exists. Some nonlinear results (e.g. vector magnitudes) that would result in non-Gaussian processes in the time domain are not available in the frequency domain.

#### Statistics
The result process is linearly mapped from an underlying process (e.g. wave elevation) and can be assumed to be a zero-mean stationary Gaussian process (about its static value).

**Spectral density:**
\begin{equation}
    S_{rr}(f_n) = \frac{r(f_n)\, r(f_n)^*}{df_n}
\end{equation}

**Spectral moments** (calculated from discretised result process):
\begin{equation}
    m_i = \sum_n f_n^i\, r(f_n)\, r(f_n)^*
\end{equation}

**Standard deviation:** $\sigma = \sqrt{m_0}$

**Mean period of zero up-crossings:** $T_z = \sqrt{\frac{m_0}{m_2}}$

**Mean period of crests:** $T_c = \sqrt{\frac{m_2}{m_4}}$

**Spectral bandwidth:** $\epsilon = \sqrt{1 - \frac{m_2^2}{m_0m_4}} = \sqrt{1 - \left(\frac{T_c}{T_z}\right)^2}$

**Most probable maximum (MPM)** of the dynamic part, occurring in duration $T$:
\begin{equation}
    \textrm{MPM} = \sigma \sqrt{2 \ln \left(\frac{T}{T_z}\right)}
\end{equation}
Calculated under the Rayleigh distribution assumption (appropriate for stationary Gaussian process). When solving at *low* frequency for a vessel's slow drift response, which can be strongly non-Gaussian, the Rayleigh assumption might be inadequate and yield poor extreme estimates.

**RAO amplitude** (wave frequency solve with single spectrum, no spreading):
\begin{equation}
    \lvert\textrm{RAO}\rvert = \sqrt{\frac{S_{rr}(f)}{S_{\eta\eta}(f)}}
\end{equation}

### Regular wave analysis
The above theory pertains to stochastic analysis. However, for *wave* frequency solution frequencies, the solver can alternatively be used with a single regular linear Airy wave. Rather than solving for a stochastic response process, a single harmonic wave component is mapped to a single harmonic response component using the same linear transfer functions.

Drag linearisation is still by minimising mean square error, with expectations evaluated by integrating in time over a single wave cycle (since the wave is deterministic). Result types associated with the stochastic solution (spectral density, spectral moments, MPM, $T_z$, $T_c$, spectral response) are **not** available for regular wave analysis.

This mode is included principally for in-house testing and is not documented in full detail.

## Cross-References
- [[Dynamicanalysis.md|Dynamic analysis]] -- overview of time and frequency domain approaches
- [[Generaldata,Frequencydomain.md|General data: Frequency domain]] -- solution frequencies, tolerance, max iterations settings
- [[Waves,Wavespectra.md|Wave spectra]] -- wave elevation spectrum definition
- [[Wavetheory.md|Wave theory]] -- spectrum discretisation methods
- [[Vesseltheory,Frequencydomain.md|Vessel theory: Frequency domain]] -- wave drift load processes and vessel QTF
- [[Frictiontheory.md|Friction theory]] -- critical deflection $D_\mathrm{crit}$
- [[Linetheory,Hydrodynamicandaerodynamicloads.md|Line theory: Hydrodynamic loads]] -- line drag
- [[6Dbuoytheory,Lumpedbuoyaddedmass,dampinganddrag.md]] -- lumped buoy drag
- [[6Dbuoytheory,Sparbuoyandtowedfishdrag.md]] -- spar buoy and towed fish drag
- [[3Dbuoytheory.md]] -- 3D buoy drag
- [[Morisonelements.md|Morison elements]] -- Morison element drag
- [[Vesseltheory,Otherdamping.md|Vessel theory: Other damping]] -- vessel other damping
- [[Vesseltheory,Currentandwindloads.md|Vessel theory: Current and wind loads]] -- vessel yaw rate drag
- [[Dynamicanalysis,Timehistorysynthesis.md|Time history synthesis]] -- synthesising time histories from frequency domain
- [[Results,Producingresults.md|Results]] -- results form
- [[Results,Statistics.md]] -- statistics results
- [[Results,Spectraldensitygraphs.md]] -- spectral density graphs
- [[Environment,Wavedriftfrequencies.md]] -- wave drift frequencies
- [[Environment,Dataforrandomwaves.md]] -- wave data seed
- [[Results,Rangegraphs.md]] -- range graphs
