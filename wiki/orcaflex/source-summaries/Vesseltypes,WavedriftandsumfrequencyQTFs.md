---
title: "Vessel types: Wave drift and sum frequency QTFs"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseltypes,WavedriftandsumfrequencyQTFs.htm"
toc_path: "Modelling, data and results|Vessels|Vessel types"
source_hash: "098b3671cf9ff48def73f4e76be6e25752dbb747.html"
topics: [vessel types, wave drift, sum frequency, QTFs, quadratic transfer functions, Newman approximation, full QTFs, second order loads, slow drift]
entities_referenced: [Vessel, VesselType]
concepts_referenced: [wave drift QTF, sum frequency QTF, Newman approximation, full QTFs, diagonal QTFs, off-diagonal QTFs, QTF interpolation, QTF symmetry, unidirectional QTFs, bidirectional QTFs, QTF cutoff period, wave drift damping, Froude scaling, second order loads, slow drift, ringing]
related_pages: [Vesseltypes.md, Vesseldata,Calculationdata.md, Vesseldata.md, Vesseltheory,Wavedriftandsumfrequencyloads.md, Vesseltypes,Conventions.md, Vesseltheory,Framesofreference.md, Vesselmodellingoverview.md, Directionconventions.md, Modellingvesselslowdrift.md, Importinghydrodynamicdata.md, Importinghydrodynamicdata,Generictextfiles.md, Useofdiffractionanalysisdata.md]
last_ingested: "2026-05-05"
---
# Vessel types: Wave drift and sum frequency QTFs

## Summary
This page describes the wave drift and sum frequency quadratic transfer function (QTF) data on the vessel type data form. It covers two methods for wave drift: Newman's approximation (requiring only diagonal/mean drift QTFs, with no phase data, and interpolating off-diagonal terms via geometric means) and full QTFs (complete matrices). The page details QTF origin, phase origin, data entry for both methods, direction and period interpolation, unidirectional vs bidirectional data, symmetry treatment, upper/lower triangle specification for efficiency, and the tapered cutoff period to focus computation on relevant frequency ranges. Sum frequency QTFs always require the full QTF method.

## Key Content

Wave drift loads can be important for moored vessels, since they include low frequency components that might excite slow drift motion. Sum frequency loads include high frequency components that can be important in systems with high frequency natural modes, such as ringing of TLPs.

**Note:** Wave drift load is only calculated if **wave drift load (2<sup>nd</sup> order)** is an included effect. Sum frequency QTF load is only calculated if **sum frequency load (2<sup>nd</sup> order)** is an included effect. These loads only affect vessel motion if primary motion is set to a **calculated** option.

QTFs, like wave load RAOs, are given in dimensional form with respect to waves of unit amplitude. Translational QTFs have units of force per unit length squared $(F/L^2)$, rotational QTFs of moments per unit length squared $(FL/L^2)$.

### QTF specification method (wave drift only)
For wave drift load (but not sum frequency), OrcaFlex supports two methods:

1. **Newman's approximation:** Requires far fewer data (only diagonal QTF data defining the mean wave drift load, no phase). The Newman approximation extrapolates off-diagonal values. Much less computationally intensive than full QTFs.
2. **Full QTFs:** Generally preferable but requires much more data and computation.

The Newman method is not appropriate for sum frequency load -- full QTF data must always be used.

### QTF origin
The point on the vessel to which the QTFs apply. The second order wave load is applied at this point. Wave drift damping (if included) is calculated using the low frequency primary motion velocity of this point. Defined relative to OrcaFlex vessel axes.

### QTF phase origin
Full QTF phases are defined relative to the time the wave passes the QTF phase origin. The phase origin coordinates are given relative to OrcaFlex vessel axes. Often same as QTF origin (set coordinates to '~'). Does not apply to Newman's approximation QTFs.

### QTF data for Newman's approximation method
Only diagonal terms of the full QTF matrix are given (mean wave drift QTFs, real-valued, no phase). Off-diagonal QTFs are approximated by geometric means of diagonal QTFs for the two directions and periods involved.

Entry is similar to RAO data:

1. For each draught, QTF tables for each wave direction. Insert/delete directions via buttons.
2. Vessel type direction conventions apply.
3. Symmetry automatically generates QTF tables for reflected directions.
4. Each table has data for a range of wave periods/frequencies.
5. QTFs are interpolated on direction and period as required.

### QTF data for full QTF method
Entered in a single table with rows containing:

1. Vessel-relative directions $\beta_1$ and $\beta_2$ of a pair of wave components.
2. Periods $\tau_1$ and $\tau_2$ or corresponding frequencies.
3. QTF amplitudes and phases for each of six DOFs, $Q(\beta_1,\beta_2,\tau_1,\tau_2)$.

The number of rows can be very large: for $n_\beta$ directions and $n_\tau$ periods, a complete table has $n_\beta^2\,n_\tau^2$ rows (e.g. 12 directions x 26 periods = 97,344 rows). Data cannot be typed in manually -- must be imported or pasted.

#### Data reduction categories

**1: Unidirectional vs bidirectional data**
- **Bidirectional:** any rows with $\beta_1\neq\beta_2$. Must provide data for all $n_\beta^2$ direction combinations.
- **Unidirectional:** all rows have $\beta_1=\beta_2$. Only $n_\beta$ direction pairs specified (reduced by factor $1/n_\beta$). For differing directions, OrcaFlex approximates using the mean direction. Bidirectional is preferable when sea state includes multiple directions.

**2: Symmetric data**
For unidirectional QTF data only, symmetry reduces the number of directions required. For bidirectional QTFs, vessel symmetry does not lead to simple reductions -- QTFs for *all* direction combinations are required, covering the full 360 degrees.

**Warning:** If vessel type symmetry includes a plane of symmetry, bidirectional full QTFs **must** cover the full 360 degree range of directions.

**3: Upper or lower triangle only**
QTF theory shows sum frequency QTFs are symmetric and difference frequency QTFs are conjugate-symmetric:
$$
\begin{aligned}
    Q_\mathrm{d}(\beta_i,\beta_j,\tau_i,\tau_j) &= Q_\mathrm{d}(\beta_j,\beta_i,\tau_j,\tau_i)^* \\
    Q_\mathrm{s}(\beta_i,\beta_j,\tau_i,\tau_j) &= Q_\mathrm{s}(\beta_j,\beta_i,\tau_j,\tau_i)
\end{aligned}
$$

OrcaFlex allows entry of **upper triangle** ($\tau_2\geq\tau_1$), **lower triangle** ($\tau_2\leq\tau_1$), or **both**. If only one triangle is given, OrcaFlex uses symmetry to obtain the other, reducing data by almost factor 2. If both are given, OrcaFlex enforces symmetry using averaged QTFs:
$$
\begin{aligned}
    \bar{Q}_\mathrm{d}(\beta_i,\beta_j,\tau_i,\tau_j) &= \tfrac12 [ Q_\mathrm{d}(\beta_i,\beta_j,\tau_i,\tau_j) +  Q_\mathrm{d}(\beta_j,\beta_i,\tau_j,\tau_i)^* ] \\
    \bar{Q}_\mathrm{s}(\beta_i,\beta_j,\tau_i,\tau_j) &= \tfrac12 [ Q_\mathrm{s}(\beta_i,\beta_j,\tau_i,\tau_j) +  Q_\mathrm{s}(\beta_j,\beta_i,\tau_j,\tau_i) ]
\end{aligned}
$$

#### QTF cutoff period
The full QTF calculation involves a double summation over all pairs of wave components. A **cutoff period** reduces computation:

- **Wave drift cutoff period:** Contributions with periods **less than** this are suppressed (low frequency, long-period contributions are significant). Set to zero to include all.
- **Sum frequency cutoff period:** Contributions with periods **greater than** this are suppressed (high frequency, short-period contributions are of interest). Set to infinity to include all.

OrcaFlex tapers the cutoff by gradually scaling down (not suppressing completely) contributions with periods up to 10% beyond the cutoff, to avoid discontinuity in the QTF load.

### Obtaining QTF data
All QTF data can generally be obtained from diffraction program results. OrcaFlex can import directly from OrcaWave, AQWA, WAMIT, and (for Newman QTFs) many other formats with OrcaFlex-specific markers added.

**Warning:** Conventions settings apply to all draughts and to both RAOs and QTFs. If RAO and QTF data use different conventions, account for this when importing.

OrcaFlex may modify input QTFs before use to make best use of diffraction analysis data, using the QTF data source conventions.

## Cross-References
- [[Vesseltypes.md]] -- vessel type data form and draughts
- [[Vesseldata,Calculationdata.md]] -- included effects and primary motion
- [[Vesseldata.md]] -- vessel length (Froude scaling)
- [[Vesseltheory,Wavedriftandsumfrequencyloads.md]] -- detailed QTF theory
- [[Vesseltypes,Conventions.md]] -- direction and phase conventions
- [[Vesseltheory,Framesofreference.md]] -- vessel axes for origin definition
- [[Vesselmodellingoverview.md]] -- included effects motion dependence
- [[Directionconventions.md]] -- wave direction conventions
- [[Modellingvesselslowdrift.md]] -- modelling vessel slow drift
- [[Importinghydrodynamicdata.md]] -- data import overview
- [[Importinghydrodynamicdata,Generictextfiles.md]] -- generic QTF import
- [[Useofdiffractionanalysisdata.md]] -- modification of input QTFs before use
