---
title: "Waves: Cnoidal theory"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Waves,Cnoidaltheory.htm"
toc_path: "Theory|Environment theory|Waves"
source_hash: "511d58c0463046b023c35c7f987467bd4eed1b09.html"
topics: ["theory", "waves", "cnoidal", "shallow-water", "Fenton", "wave-kinematics"]
entities_referenced: []
concepts_referenced: ["cnoidal-wave-theory", "shallow-water-waves", "Jacobian-elliptic-functions", "Iwagaki-approximation", "wave-dispersion"]
related_pages: ["orcflex/source-summaries/Wavetheory.md", "orcflex/source-summaries/Waves,Deanstreamfunctiontheory.md"]
last_ingested: "2026-05-05"
---
# Waves: Cnoidal theory

## Summary
Steady periodic water wave theory for long waves in shallow water (contrast with Stokes' 5th). Uses Fenton's later (1990, 1995) approach based on a 5th order stream function with Jacobian elliptic function cn rather than cosines. Applicable only to long shallow-water waves ($m$ close to 1).

## Key Content

### Background
- High-order cnoidal theory of Fenton (1979) was the standard but gave unsatisfactory particle velocity predictions
- Superseded by Fenton (1990, 1995) using a shallowness parameter $\delta$ rather than $\epsilon = H/d$
- 5th order stream function representation using Jacobian elliptic function cn

### The Jacobian elliptic function cn
- Parameters: $x$ (as usual) and $m$ which controls how "cusped" the function is
- $m{=}0$: cn = cos (standard trigonometric)
- $m{=}1$: solitary wave of infinite length
- Long shallow-water waves have $m$ close to 1

### Solution method
1. **Determine $m$** from the implicit dispersion relationship equation
2. **Bisection method** used since the equation has singular behaviour at $m{=}1$ causing Newton's method to fail
3. **Iwagaki approximation**: With $m$ known, take $m{=}1$ in all cases except where $m$ is the argument of an elliptic or Jacobian function. Highly accurate in practice.

### Applicability
Cnoidal theory is applicable only to long shallow-water waves. In direct contrast to Stokes' 5th order theory.

## Cross-References
- [[Wavetheory.md|Wave theory]] — overview of all wave theories
- [[Waves,Stokes'5th.md|Stokes' 5th]] — contrasting deep water theory
- [[Waves,Deanstreamfunctiontheory.md|Dean stream function theory]] — related wave theory
