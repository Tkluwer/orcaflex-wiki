---
title: "Waves: Seabed effects"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Waves,Seabedeffects.htm"
toc_path: "Theory|Environment theory|Waves"
source_hash: "dbbacc40919809864163cb051b99c6ac710c4aa0.html"
topics: [seabed effects, nominal depth, non-horizontal seabed, wave truncation, nonlinear waves, shallow water, wave reference depth]
entities_referenced: ["Environment"]
concepts_referenced: [nominal depth, seabed, wave theory, nonlinear waves, shallow water waves, wave truncation, seabed bathymetry]
related_pages: ["Waves,Nonlinearwavetheories.md", "Waves,Rangesofapplicability.md", "Wavetheory.md"]
last_ingested: "2026-05-05"
---
# Waves: Seabed effects

## Summary
This page explains how OrcaFlex handles the seabed in wave theory calculations. All wave theories use the nominal depth, and for nonlinear waves in shallow water the wave form depends heavily on depth. When the seabed is non-horizontal, the user must choose a nominal depth appropriate for the most wave-sensitive part of the model. OrcaFlex truncates wave motion below the wave reference depth: at all points $(x,y,z)$ with $z \lt -d$, wave kinematics are set to those at $(x,y,-d)$.

## Key Content

The depth used for all the wave theory calculations is the nominal depth. For nonlinear waves in particular, in shallow water, the form of the wave is heavily dependent on the water depth. For non-horizontal seabeds this depth varies, so you should in this case take care that you choose a nominal depth that is appropriate for the part of your model which is most sensitive to wave motion.

OrcaFlex adopts the policy of *truncating* the wave motion at all points below the wave reference depth. In other words, for all points $(x,y,z)$ for which $z{\lt}{-}d$, we take the wave kinematics to be those at position $(x,y,-d)$.

## Cross-References
- [[Waves,Nonlinearwavetheories.md|Nonlinear wave theories]] -- the theories that depend on water depth
- [[Waves,Rangesofapplicability.md|Ranges of applicability]] -- Ursell number depends on nominal depth
- [[Wavetheory.md|Wave theory]] -- overview of wave theory including regular waves

The following pages are referenced from this source but have not yet been ingested:
- Environment,Seabeddata.htm#NominalDepth -- nominal depth data
