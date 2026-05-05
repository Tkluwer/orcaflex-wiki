---
title: "Dynamic analysis: Time history synthesis"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Dynamicanalysis,Timehistorysynthesis.htm"
toc_path: "Theory|Dynamic analysis"
source_hash: "8dd1a821c7ba8f9c613fff1be203dca3b4b84fef.html"
topics: ["dynamics", "frequency-domain", "time-history-synthesis", "realisation", "replay", "phase"]
entities_referenced: ["Vessel"]
concepts_referenced: ["frequency-domain-analysis", "time-history-synthesis", "realisation-data", "stochastic-processes", "wave-drift", "wave-frequency", "low-frequency"]
related_pages: ["Dynamicanalysis,Frequencydomainsolution.md", "Replays.md", "Results,TimehistoryandXYgraphs.md", "Results,Rangegraphs.md", "Wavetheory.md"]
last_ingested: "2026-05-05"
---
# Dynamic analysis: Time history synthesis

## Summary
This page describes time history synthesis -- the process of generating a deterministic time domain realisation from the stochastic processes arising from a frequency domain solution. It explains which data are classified as 'realisation data' (affecting the synthesised realisation but not the frequency domain solution itself), how realisations are synthesised from wave frequency, wind, and wave drift load processes, and the correlation (or lack thereof) with equivalent time domain simulations. Important caveats about the qualitative nature of synthesised results are highlighted.

## Key Content

### Purpose
The results of a frequency domain analysis are necessarily statistical in nature: the statistics are those of the result over all possible realisations, and any *quantitative* judgements should be based on these statistics. However, an understanding of the underlying system and the ability to make *qualitative* judgements is often more naturally gained by viewing the results in the time domain. Time history synthesis enables this.

Time history synthesis generates a single, deterministic time domain realisation from the stochastic processes arising from the frequency domain solution. OrcaFlex does this internally, enabling replays, time histories and envelope range graphs from frequency domain results.

### Timing specification
Replays and time history reporting of frequency domain results are much the same as for time domain results. However, without a time step and simulation start/finish times, the period must be specified:
- **Replay**: start time, finish time, and sample interval defined by **replay parameters**.
- **Time histories and envelope range graphs**: start time and finish time on the **results form**, sample interval on the **results page of the general data form**.

When synthesising a replay, contact drawing is intentionally based on the static state model -- this is the state in which the system is linearised for frequency domain solution.

### Realisation data
Certain input data are classified as **realisation data** -- data that affects the synthesised realisation of time histories but does not impact the frequency domain solution:

1. User specified seeds, wave seed, wave origin, wave time origin, user specified wave component phase.
2. Wind seed and wind time origin.
3. Wave drift load component seed.

In a frequency domain dynamic analysis, realisation data can be modified after the dynamic analysis is complete since they only affect the synthesised realisation.

### Synthesis method
Broadly, to synthesise a time history of a particular result, the harmonic components of the result process (which define the dynamic part) are each assigned a random phase and superimposed on the static part.

**Wave frequency processes** (first order wave loading): The user-defined wave seed assigns random phases consistently with time domain analysis. For a system well approximated as linear, undergoing only wave frequency loading, the synthesised realisation will show strong correlation with the corresponding time domain simulation.

**Wind velocity processes** (low frequency solve with only wind loading): The user-defined wind seed assigns random phases in a manner consistent with time domain analysis. Strong correlation with time domain simulation expected.

**Wave drift load processes** (low frequency solve with vessel including wave drift load): The wave drift load process is **not** correlated with the wave elevation process in the frequency domain treatment. The user-defined wave drift load component seed assigns random phase. In time domain analysis the wave drift load is entirely deterministic (calculated at each time step from wave components). This means synthesised realisations **will not be correlated** with time domain simulation -- it is not possible to tie them to a common time origin.

> **Notes:**
> - Always remember that time domain synthesis of a single, finite length realisation from a frequency domain process is aimed at enabling *qualitative* judgments. *Quantitative* results should only ever be drawn directly from the frequency domain process which completely describes the statistics of the linear solution.
> - In a replay synthesised from a frequency domain solution, it can appear as if a parent and child, connected at an offset, are not in a rigid body system. This is because the motion of each object's frame is defined by its linear response process but the motion of a point on an object, undergoing finite rotation, is nonlinear. The vertices used for an object's drawing are determined in a fully nonlinear fashion, from the linear motion of the object's frame, so the drawing will not deform as the object rotates.

## Cross-References
- [[Dynamicanalysis,Frequencydomainsolution.md|Frequency domain solution]] -- the source of the stochastic processes
- [[Replays.md|Replays]] -- replay functionality
- [[Replayparameters.md|Replay parameters]] -- replay timing specification
- [[Results,TimehistoryandXYgraphs.md|Time history and XY graphs]] -- time history reporting
- [[Results,Rangegraphs.md|Range graphs]] -- envelope range graphs
- [[Wavetheory.md|Wave theory]] -- spectrum discretisation and random phase assignment
- [[Generaldata,Results.md|General data: Results]] -- sample interval for time history synthesis, wave drift load component seed
- [[Results,Producingresults.md|Results form]] -- start and finish time specification
- [[Environment,Dataforrandomwaves.md]] -- wave seed
- [[Environment,Wavedata.md]] -- wave origin, wave time origin
- [[Environment,Dataforuserspecifiedwavecomponents.md]] -- user specified wave component phase
- [[Environment,Winddata.md]] -- wind seed, wind time origin
- [[Vesseltheory,Frequencydomain.md]] -- wave drift load processes
- [[Vesseldata,Calculationdata.md]] -- vessel included effects (wave drift load)
