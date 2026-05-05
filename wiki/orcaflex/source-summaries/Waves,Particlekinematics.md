---
title: "Waves: Particle kinematics"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Waves,Particlekinematics.htm"
toc_path: "Theory|Environment theory|Waves"
source_hash: "e5b09a61e21e6f0077ff966e65ad90147052ce67.html"
topics: [particle kinematics, wave kinematics, apparent acceleration, real acceleration, Lagrangian, Eulerian, Morison's equation, Airy wave theory, nonlinear wave theories]
entities_referenced: []
concepts_referenced: [particle kinematics, apparent acceleration, real acceleration, Lagrangian frame, Eulerian frame, Morison's equation, pressure gradient, Airy wave theory, nonlinear wave theories, Venturi effect]
related_pages: ["Wavetheory.md", "Waves,Kinematicstretching.md", "Waves,Nonlinearwavetheories.md"]
last_ingested: "2026-05-05"
---
# Waves: Particle kinematics

## Summary
This page discusses a critical distinction in wave kinematics computation: whether to use apparent (Eulerian) or real (Lagrangian) accelerations. For Airy wave theory, which assumes very small waves, apparent and real accelerations are effectively equal, so OrcaFlex computes apparent accelerations. For nonlinear wave theories, real accelerations are used in all cases. This matters because accelerations are used in Morison's equation to compute pressure gradients that result in forces on objects, and apparent acceleration alone can give misleading results (as demonstrated by the Venturi tube example from Tucker 1991).

## Key Content

An important consideration for computing the wave kinematics is whether to use apparent or real quantities. That is, should we compute velocities and accelerations relative to a fixed point in the fluid (Eulerian) or relative to an individual water particle (Lagrangian)? For velocities there is no confusion as the two concepts coincide but there is an issue for accelerations.

The accelerations are used by OrcaFlex in relation to Morison's equation in order to compute pressure gradients, which in turn result in forces being applied to objects. Tucker (1991) gives an example of a Venturi tube with zero apparent acceleration throughout the tube but a non-zero pressure gradient! For the linear theory of Airy, which is based on the assumption that the wave is very small, then apparent and real accelerations are effectively equal and OrcaFlex computes apparent accelerations for Airy wave theory. For the nonlinear theories, real accelerations are used in all cases.

## Cross-References
- [[Wavetheory.md|Wave theory]] -- overview of Airy and nonlinear wave theories
- [[Waves,Kinematicstretching.md|Kinematic stretching]] -- how Airy wave kinematics are extended above MWL
- [[Waves,Nonlinearwavetheories.md|Nonlinear wave theories]] -- the nonlinear theories where real accelerations are used

The following pages are referenced from this source but have not yet been ingested:
- Morison'sequation.htm -- Morison's equation for wave loading
- Referencesandlinks.htm#Tucker1991 -- Tucker 1991 reference
