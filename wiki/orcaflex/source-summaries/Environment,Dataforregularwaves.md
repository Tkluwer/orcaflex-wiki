---
title: "Environment: Data for regular waves"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Environment,Dataforregularwaves.htm"
toc_path: "Modelling, data and results|Environment"
source_hash: "d1f3dbf7dbd12f9a3bed9d52d9b6cd9892c4e537.html"
topics: [environment, waves, regular waves, Airy wave, Dean wave, Stokes' 5th, cnoidal wave, wave direction, wave height, wave period, current speed, stream function order]
entities_referenced: ["Environment"]
concepts_referenced: ["regular waves", "wave direction", "wave height", "wave period", "current speed in wave direction", "stream function order", "Dean wave theory", "Stokes' 5th", "cnoidal wave", "nonlinear wave theories"]
related_pages: ["orcflex/source-summaries/Environment,Wavedata.md", "orcflex/source-summaries/Wavetheory.md", "orcflex/source-summaries/Waves,Cnoidaltheory.md"]
last_ingested: "2026-05-05"
---
# Environment: Data for regular waves

## Summary
This page documents the data parameters for defining regular (single-component) waves in OrcaFlex. A regular wave is specified by its direction, height (trough-to-crest), and period. Additional parameters include the current speed in the wave direction (required by nonlinear wave theories that assume a constant current), and the stream function order for Dean wave theory. The current speed parameter is used in conjunction with the full current profile to compute a combined kinematics model.

## Key Content

A regular wave is a single wave component defined by wave **direction**, **height**, and **period**. Wave height is measured from trough to crest, so is twice the amplitude.

### Current speed in wave direction

The nonlinear wave theories implemented in OrcaFlex cannot account for time-varying currents, or those that vary with position. Each theory requires a constant current speed (in the wave direction) as input, which is what this data represents. This value is used in conjunction with the more general current profile to compute a broadly representative model of their combined kinematics. A value of '~' means to use the unramped current speed at the start of the simulation, at the point where a vertical line through the current origin intersects the mean water level. The current origin is the origin of the horizontal variation factor or current table, if either of these features are in use; otherwise, it is the same as OrcaFlex's global origin.

This data is relevant for Dean, Stokes' 5th and Cnoidal waves.

### Stream function order

For the Dean wave theory, you can set the order of stream function to be used. For most waves the default value will suffice but, for nearly breaking waves, the method sometimes has problems converging. If this is the case then it may be worth experimenting with different values.

## Cross-References
- [[Waves,Nonlinearwavetheories.md|Waves: Nonlinear wave theories]] (not yet ingested)
- [[Waves,Handlingofcurrent.md|Waves: Handling of current]] (not yet ingested)
- [[Environment,Currentdata.md|Environment: Current data]] -- current ramp
- [[Environment,Variationschemecurrentdata.md|Environment: Variation scheme current data]] (not yet ingested)
- [[Environment,Tabularcurrentdata.md|Environment: Tabular current data]] (not yet ingested)
- [[Waves,Deanstreamfunctiontheory.md|Waves: Dean stream function theory]] (not yet ingested)
- [[Waves,Stokes'5th.md|Waves: Stokes' 5th]] (not yet ingested)
- [[Waves,Cnoidaltheory.md|Waves: Cnoidal theory]]
