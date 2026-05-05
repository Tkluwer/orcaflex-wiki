---
title: "General data: Dynamics"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Generaldata,Dynamics.htm"
toc_path: "Modelling, data and results|General data"
source_hash: "ef1be5ae5464a44246eaf01ce399b4ae6c02abe0.html"
topics: [dynamics, solution-method, explicit-integration, implicit-integration, frequency-domain, time-domain]
entities_referenced: [Vessel, Winch, Turbine]
concepts_referenced: [explicit-integration, implicit-integration, frequency-domain-analysis, semi-implicit-euler, generalised-alpha, time-step, stability, linearisation, VIV, primary-motion, superimposed-motion, QTFs, wave-drift]
related_pages: ["Generaldata,Explicitintegration.md", "Generaldata,Implicitintegration.md", "Generaldata,Frequencydomain.md"]
last_ingested: "2026-05-05"
---
# General data: Dynamics

## Summary
This page describes the three solution methods available in OrcaFlex for dynamic analysis: explicit time domain integration, implicit time domain integration, and frequency domain solution. It covers the advantages and disadvantages of each, along with explicit lists of features that are not supported by the implicit and frequency domain solvers. This is a critical page for choosing the right solution strategy.

## Key Content

### Solution method
OrcaFlex offers the following solution methods:

1. explicit time domain integration
2. implicit time domain integration
3. frequency domain solution.

The time domain and frequency domain solution methods are used to solve for the dynamic response of the system.

### Explicit time domain integration
The explicit scheme used by OrcaFlex is semi-implicit Euler. Like all explicit schemes, this is conditionally stable. In practice this means that, in order to achieve stability, the time step must be small compared to the shortest natural nodal period. By default OrcaFlex will automatically set the time step.

### Implicit time domain integration
For implicit integration OrcaFlex uses the generalised-alpha integration scheme, which is unconditionally stable for linear systems. Constant and variable time step options are available. OrcaFlex provides two results, implicit solver iteration count and implicit solver time step, which can be used to track the performance of the implicit integration scheme.

### Limitations of implicit integration
Some of OrcaFlex's features have not been adapted for the implicit scheme. Consequently, implicit integration cannot be used with models that use any of the following features:

1. Vessels using calculated (3 DOF) or calculated (6 DOF) primary motion when some superimposed motion is also applied. Note that implicit integration *can* be used with vessels using calculated primary motion (3 DOF or 6 DOF) when no superimposed motion is applied.
2. Tension-controlled detailed winches with non-zero inertia.
3. Time domain VIV models.

### Advantages and disadvantages of time domain schemes
The explicit scheme is extremely robust and flexible. Its main drawback is that the stability requirements can result in very short time steps and correspondingly long computation times. This tends to be more significant for stiff systems, or for systems with fine segmentation. For such systems the implicit scheme can be faster, sometimes by orders of magnitude.

It is essential to consider accuracy as well as computation time. For the explicit scheme, if the simulation is stable then, in our experience, it is rare for the results to be inaccurate. We recommend that you conduct time step sensitivity studies to confirm this.

Implicit schemes, on the other hand, can quite easily achieve stability and yet produce inaccurate results. For rapidly-varying physical phenomena (e.g. snatch loads, impact, sudden line on line clashing etc.) results accuracy is likely to be an issue. We recommend that time step sensitivity studies are carried out to ensure accuracy of results. Comparisons with the explicit scheme are particularly useful for this purpose.

### Frequency domain solution
In frequency domain analysis, the dynamic response of a linearised representation of the system is solved at discrete user-specified solution frequencies.

### Advantages and disadvantages of frequency domain analysis
The advantage of conducting the solution in the frequency domain is that it can be significantly quicker than doing so in the time domain. However, the theory that underpins the frequency domain method essentially assumes that both the dynamic loading and the system's response are *linearly* related to some underlying stochastic process (e.g. the wave elevation) and also that they are stationary (i.e. the statistics do not change over time). If the case being studied is well-approximated as a linear stationary system, then the frequency domain solver should offer an accurate and efficient solution method. If there are significant nonlinearities present in the model, then the accuracy of the dynamic solution found by the frequency domain solver will be impaired. Therefore, caution and engineering judgment should be exercised when interpreting frequency domain results.

### Limitations of frequency domain analysis
Some of OrcaFlex's features have not been adapted for the frequency domain solver. These as-yet unsupported features include (but are not limited to):

1. vessel full QTFs
2. wind loading on objects other than vessels
3. variable drag coefficients (on various model objects)
4. updated mean loads and responses in steady current due to drag nonlinearity
5. line contact with containment (line contact without containment *is* supported)
6. the turbine object.

If you attempt to use any of these features in a frequency domain analysis, OrcaFlex will report an error. We intend to remove these limitations, where possible, in future releases. Some features are inherently incompatible with the frequency domain and can never be supported. These unsupported features include:

1. any time-varying or externally-derived variables, e.g. vessel motion prescribed by a time history
2. nonlinear waves, e.g. Dean stream wave.

Again, if you attempt to use such features in a frequency domain analysis, OrcaFlex reports an error.

## Cross-References
- [[Generaldata,Explicitintegration.md|General data: Explicit Integration]]
- [[Generaldata,Implicitintegration.md|General data: Implicit Integration]]
- [[Generaldata,Frequencydomain.md|General data: Frequency Domain]]
- [[Generaldata,Results.md|General data: Results]] (implicit solver iteration count, implicit solver time step)
- Explicit time domain solution, implicit time domain solution, frequency domain solution (Dynamic analysis theory)
- Vessel primary motion, superimposed motion
- Winches
- Time domain VIV models
- Vessel full QTFs, wave drift and sum frequency QTFs
- Wind loading
- Line contact modelling
- Turbine object
- Nonlinear wave theories
