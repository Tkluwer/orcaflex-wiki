---
title: "General data: Numerical damping"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Generaldata,Numericaldamping.htm"
toc_path: "Modelling, data and results|General data"
source_hash: "e7a07d02dfe215e2bd667001986ec0f59cd5d73c.html"
topics: [numerical-damping, line-target-damping, explicit-integration, tension-damping, bending-damping, torsion-damping, rayleigh-damping, finite-element]
entities_referenced: [Line]
concepts_referenced: [numerical-damping, line-target-damping, explicit-integration, rayleigh-damping, finite-element-method, critical-damping, snatch-loads, structural-damping, spurious-high-frequency]
related_pages: ["Generaldata,Dynamics.md", "Generaldata,Implicitintegration.md"]
last_ingested: "2026-05-05"
---
# General data: Numerical damping

## Summary
This page describes line target damping, a numerical damping mechanism for explicit time domain integration. It damps spurious high frequency noise inherent in finite element models without significantly affecting the physically meaningful response. Damping is specified as % critical damping at the shortest natural period of each node, independently for tension, bending, and torsion. The page contrasts this with Rayleigh damping (for structural damping at wave periods) and notes that implicit integration has built-in numerical damping.

## Key Content

### Line target damping
Finite element models may contain spurious high frequency response, a feature inherent in the finite element method. Line target damping is intended only to damp down this high frequency noise, without otherwise affecting the model. The value represents the % critical damping level that will be achieved for oscillations at the shortest natural period of each node. These oscillation periods are typically very short and depend on the segment length and stiffness values of the line section involved.

The % critical damping which results for longer oscillation periods is inversely proportional to the period, and for typical response periods (usually much longer than the shortest nodal natural periods) is usually insignificant. To achieve a significant level of damping at wave period would usually require a very high value of line target damping, and this in turn often requires short time steps and so lengthy simulations. If, therefore, you wish to model the effects of structural damping, we recommend that you use Rayleigh damping.

The target damping is specified independently for **tension**, **bending** and **torsion**. Within broad limits, this damping has little influence on the results of a simulation unless the system is subject to very rapid variations in tension or bending, for example when snatch loads occur. A value between 5% and 50% of target damping is usually appropriate. For details of the way in which these values are applied, see the theory documentation for tension, bending and torsion.

> **Note:** These data are only available when using the explicit integration scheme. The implicit integration scheme has built-in numerical damping.

## Cross-References
- [[Generaldata,Dynamics.md|General data: Dynamics]] (solution method selection)
- [[Generaldata,Implicitintegration.md|General data: Implicit Integration]] (built-in high frequency dissipation)
- Rayleigh damping
- Line theory: tension forces, bending moments, torsion moments (damping application details)
