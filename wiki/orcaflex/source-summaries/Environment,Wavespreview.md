---
title: "Environment: Waves preview"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Environment,Wavespreview.htm"
toc_path: "Modelling, data and results|Environment"
source_hash: "a83999aa2d37be7693a90abbfcf53e8cd12be7fa.html"
topics: [environment, waves, waves preview, wave profile, autocorrelation, list events, horizontal velocity, wave search, design wave, random sea]
entities_referenced: ["Environment"]
concepts_referenced: ["waves preview", "wave elevation profile", "autocorrelation", "list events", "wave search", "design wave", "horizontal velocity profile", "wave height", "wave steepness", "wave period", "zero-crossing statistics"]
related_pages: ["orcflex/source-summaries/Environment,Wavedata.md", "orcflex/source-summaries/Wavetheory.md", "orcflex/source-summaries/Environment,Dataforrandomwaves.md"]
last_ingested: "2026-05-05"
---
# Environment: Waves preview

## Summary
The waves preview page provides two principal tools for selecting an appropriate section of a random or time history wave train: list events (searches for waves matching height, steepness, or height-and-period criteria) and view profile (plots wave elevation versus time at a chosen position). Supporting features include an autocorrelation graph for judging spectral discretisation quality, a horizontal velocity versus depth plot, and statistical summaries (largest rise/fall, zero-crossing counts, estimated $H_s$ and $T_z$). The typical workflow scans for significant events, inspects them with the profile view, then sets the wave time origin to centre the simulation on the chosen event.

## Key Content

When using a random wave or a time history wave, OrcaFlex provides two preview facilities to help you to select a suitable wave, namely **list events** and **view profile**. These are provided on the waves preview page on the environment data form. They enable you to search through a period of simulation time looking for an interesting wave event. You can then set the time origins so that the simulation covers that event.

**Note:** If you are using multiple wave trains then these commands report the combined sea state from all of the wave trains.

Typically, the wave preview facilities might be used as follows. First, with the list events function, scan over a long period of simulation time (e.g. 10000 seconds or more), looking for waves sufficiently large to be of interest. For each one, use **view profile** to examine that section in more detail. Having decided which part of the wave train to use, set the wave time origin to just before the period of interest, so that the simulation covers that period. See also finding a suitable design wave, for a more detailed description of the use of the wave preview tools.

### Position

The $(X,Y)$ point to which the list events, horizontal velocity and view profile commands apply. Since wave trains vary in space as well as time you should normally set this point to be close to a system point of interest, such as a riser top end position.

### Period

The simulation time period, given by starting time and duration, over which the view profile, view autocorrelation, and list events commands apply.

### View profile

Plots a time history of wave elevation at the given position, over the given simulation time period.

### View autocorrelation

Plots the autocorrelation coefficient function of the discretised total wave process, i.e. the process of all wave components across all wave trains.

This is available for both regular and irregular waves, but is only really useful for irregular waves. The autocorrelation of a regular wave does not decay -- it repeats at wave period, which is just a reminder that a repeating wave process is being modelled.

The autocorrelation of irregular waves is a way of judging whether a particular discretisation will give reasonable statistical modelling of the continuous-spectrum process it aims to represent. The real-world continuous-spectrum process autocorrelation will decay to very small values after only a few peak wave periods. The *discretised* process will also decay initially, but then show more significant correlation for longer time lags, due to the discretisation into a finite number of wave components. You should use a number of wave components that is sufficiently large enough that the autocorrelation function decays to a reasonably small value and stays small throughout the simulation period, otherwise the simulations will contain unrealistic correlation and not be statistically representative of the real-world continuous-spectrum process.

### List events

This command searches for individual waves within a random sea which satisfy a given set of criteria. All the matching wave events in the specified simulation time interval, at the given position, are reported.

The criteria may be defined in one of two ways, according to the wave search method:

1. **Height or steepness** searches for rises *or* falls that exceed either the given height H, or (providing the sea state is uni-directional) for which the wave steepness exceeds the given value S. The steepness criterion is only applied to uni-directional sea states: steepness is measured in the wave direction, so is only meaningful if all wave components are in the same direction.
2. **Height and period** searches for wave events matching, subject to the given tolerance, both the specified wave height H *and* the specified wave period T.

For each event, the height (total rise or fall) is given. An equivalent period is derived from the time interval between the peak and trough, and from these and the nominal depth we calculate a corresponding Airy wave of the same height and period and report its properties.

If there is only one wave train then, for comparison purposes, a reference wave is reported at the top of the table. This is the Airy wave whose height and period match the $H_s$ and $T_z$ of the random wave train.

Finally, various wave elevation statistics are reported for the position and period of time specified. These include the largest rise and fall, the highest crest and lowest trough, the number of up and down zero-crossings and the sample's estimated $H_s$ and $T_z$ values. These statistics enable you to judge how typical this wave elevation sample is, compared to the whole spectrum.

### Horizontal velocity

Plots the wave horizontal velocity variation with depth, at the specified $(X, Y)$ position at the given simulation time.

## Cross-References
- [[Environment,Wavedata.md|Environment: Wave data]] -- wave trains, wave time origin
- [[Wavetheory.md|Wave theory]] -- autocorrelation coefficient function
- [[Environment,Settinguparandomsea.md|Environment: Setting up a random sea]] (not yet ingested) -- finding a suitable design wave
- [[Dynamicanalysis.md|Dynamic analysis]] (not yet ingested) -- time origins
- [[Environment,Seabeddata.md|Environment: Seabed data]] (not yet ingested) -- nominal depth
- [[Environment,Dataforrandomwaves.md|Environment: Data for random waves]] -- random wave data
