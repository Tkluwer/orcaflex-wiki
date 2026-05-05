---
title: "Waves: Stokes' 5th"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Waves,Stokes'5th.htm"
toc_path: "Theory|Environment theory|Waves"
source_hash: "865f46e7214c46a53b309e0dd09dfdbc04d5cc25.html"
topics: [Stokes' 5th, nonlinear waves, deep water, steep waves, Fenton, Skjelbreia and Hendrickson, wave number, dispersion relationship, Newton's method, power series]
entities_referenced: []
concepts_referenced: [Stokes' 5th order wave theory, Fenton's 5th order theory, Skjelbreia and Hendrickson theory, wave number, dispersion relationship, Newton's method, power series expansion, truncation error, deep water waves]
related_pages: ["Waves,Nonlinearwavetheories.md", "Waves,Rangesofapplicability.md", "Waves,Cnoidaltheory.md", "Waves,Deanstreamfunctiontheory.md", "Waves,Physicallyimplausiblesolutions.md"]
last_ingested: "2026-05-05"
---
# Waves: Stokes' 5th

## Summary
This page describes the Stokes' 5th order wave theory as implemented in OrcaFlex. Rather than the classic Skjelbreia and Hendrickson (1961) formulation (which uses $ak$ as the expansion parameter and cannot converge for very steep waves), OrcaFlex implements Fenton's (1985) 5th order theory, which uses $kH/2$ as the expansion parameter and is more accurate. The wave number $k$ is computed first by solving the nonlinear dispersion relationship with Newton's method, then coefficients are used in power series to find the surface profile and kinematics. The theory is inherently limited by truncation of terms beyond 5th order, making it a deep water, steep wave theory unsuitable for long waves in shallow water.

## Key Content

The engineering industry's standard reference on 5th order Stokes' wave theory is Skjelbreia and Hendrickson (1961), which presents a 5th order Stokes' theory with expansion term $ak$ where $a$ is the amplitude of the fundamental harmonic and $k=2\pi/L$ is the wave number ($L=$ wavelength). The length $a$ has no physical meaning, and choosing $ak$ as expansion parameter means that convergence for very steep waves cannot be achieved.

Fenton (1985) subsequently presented a 5th order Stokes' theory based instead around an expansion term $kH/2$ ($H=$ wave height), and demonstrated that it is more accurate than Skjelbreia and Hendrickson's original theory. We therefore implement Fenton's theory in OrcaFlex. It is worth noting that the linear theory of Airy is a 1st order Stokes' theory.

Assuming that the wave train data supplied are water depth, wave height and wave period, then the wave number $k$ must be computed before the theory can be applied. This is done by solving a nonlinear implicit equation in terms of $k$, the dispersion relationship, using Newton's method. Once $k$ is known, a number of coefficients are calculated and these are used in power series expansions to find the surface profile and wave kinematics.

### Accuracy

Inherent in the 5th order method is a truncation of all terms of order greater than 5. For long waves in shallow water, these discarded terms become significant and make the theory invalid. Essentially this is a deep water, steep wave theory. See ranges of applicability for a discussion of the validity of the different theories.

## Cross-References
- [[Waves,Nonlinearwavetheories.md|Nonlinear wave theories]] -- overview of all nonlinear theories
- [[Waves,Rangesofapplicability.md|Ranges of applicability]] -- guidance on when Stokes' 5th is valid (Ursell number $\ll 40$)
- [[Waves,Cnoidaltheory.md|Cnoidal theory]] -- the contrasting shallow-water long-wave theory
- [[Waves,Deanstreamfunctiontheory.md|Dean stream function theory]] -- numerical alternative without truncation issues
- [[Waves,Physicallyimplausiblesolutions.md|Physically implausible solutions]] -- anomalies from misapplied Stokes' 5th

The following pages are referenced from this source but have not yet been ingested:
- Referencesandlinks.htm#SkjelbreiaandHendrickson61 -- Skjelbreia and Hendrickson 1961
- Referencesandlinks.htm#Fenton1985 -- Fenton 1985
