---
title: "Results: Range graphs"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Results,Rangegraphs.htm"
toc_path: "User interface|Results"
source_hash: "baa01872f0a6c7c5453540afb078dffef283b98e.html"
topics: [results, range-graphs, envelope, standard-deviation, extremes, arc-length, line, turbine, frequency-domain, time-domain, line-feeding]
entities_referenced: ["Line", "Turbine"]
concepts_referenced: ["range-graph", "envelope-range-graph", "std-dev-range-graph", "extremes-range-graph", "most-probable-maximum", "range-jump-suppression", "line-feeding", "allowable-tension", "allowable-stress", "minimum-bend-radius", "segment-Euler-load", "code-check"]
related_pages: ["Results,Producingresults.md", "Results,Selectingresults.md", "Results,Statistics.md", "Results,Spectraldensitygraphs.md", "Results,TimehistoryandXYgraphs.md", "Dynamicanalysis,Timehistorysynthesis.md", "Dynamicanalysis,Frequencydomainsolution.md", "Linetypes,Limitsdata.md", "Linetypes,Stressdata.md", "Modellinglinefeeding.md", "Turbineresults.md", "Codechecks.md", "Graphs.md", "Lines.md", "Turbines.md"]
last_ingested: "2026-05-05"
---
# Results: Range graphs

## Summary
Range graphs show results as a function of arc length along a line or a turbine blade. Three forms are available: envelope range graphs (showing minimum, mean, and maximum values during a specified simulation period, with extra curves for limits like allowable tension, minimum bend radius, and allowable stress), standard deviation range graphs (showing the standard deviation of the result along the arc length, for both time and frequency domain), and extremes range graphs (showing the most probable maximum of the dynamic part of the result for frequency domain only). Special considerations apply for lines using line feeding.

## Key Content

### Overview
Range graphs show results as a function of arc length along a [line](Lines.htm) or a [turbine](Turbines.htm) blade. Three different forms of range graph are available.

### Envelope range graphs
These show the values the variable took, during a specified part of the simulation. In particular:

1. The graph shows the minimum, mean and maximum values that the variable took during the specified part of the simulation, with the exception that the line clearance range graphs only show the minimum value. Static state graphs show the value of the variable in statics. For frequency domain dynamics, the output is based on [synthesised time histories](Dynamicanalysis,Timehistorysynthesis.htm).
2. Effective tension range graphs have extra curves showing the segment Euler load and the [allowable tension](Linetypes,Limitsdata.htm#LineTypeMaxTension) value (as specified on the line types data form).
3. Bend moment range graphs have an extra curve showing the maximum permitted bend moment (EI / [minimum bend radius](Linetypes,Limitsdata.htm#LineTypeMinBendRadius) specified on the line types data form).
4. Curvature range graphs have an extra curve showing the maximum permitted curvature (the reciprocal of the [minimum bend radius](Linetypes,Limitsdata.htm#LineTypeMinBendRadius) specified on the line types data form).
5. Bend radius range graphs have an extra curve showing the [minimum bend radius](Linetypes,Limitsdata.htm#LineTypeMinBendRadius) specified on the line types data form.
6. Stress range graphs show the [allowable stress](Linetypes,Stressdata.htm#LineTypeAllowableStress) (as specified on the line types data form).
7. Range graphs for [code check](Codechecks.htm) results have an extra curve showing the maximum allowable value.
8. A standard deviation curve can also be added to a range graph -- to do this edit the graph's properties (by double clicking on the graph) and set the standard deviation curve's visible property (by default the curves are not visible). Two curves are then drawn, at $\textrm{Mean}\pm x\sigma$, where $x$ is a user chosen value and $\sigma$ is the standard deviation. The standard deviation is calculated from all the samples that lie in the simulation period chosen for the graph.

### Std. dev. range graphs
These show the standard deviation of the result, as a function of arc length along the line or turbine blade. These graphs are available for both time domain and frequency domain dynamics. For time domain, the standard deviation is calculated from the time history over the specified period. For frequency domain, the [standard deviation](Results,Statistics.htm#FrequencyDomainStatistics) is calculated as the square root of the zeroth moment of the [result spectrum](Results,Spectraldensitygraphs.htm).

### Extremes range graphs
These show the [most probable maximum](Results,Statistics.htm#FrequencyDomainStatistics) (MPM) of the *dynamic* part of the result occurring in the [storm duration](Results,Producingresults.htm#ResultsFrequencyDomainExtremeStatisticsStormDuration), as a function of arc length along the line. These graphs are available for frequency domain dynamics only.

### To obtain a range graph:
1. Select the **range graph** [result type](Results,Producingresults.htm#ResultType).
2. Select the desired **range graph type**. This can be **envelope**, **std. dev.** or **extremes**.
3. Select the [object](Results,Producingresults.htm#ResultsObject), which must be a line or turbine object.
4. For a turbine object, select the [turbine blade](Turbineresults.htm#TurbineBladeResults).
5. Select the arc lengths. This can be the entire line or turbine blade, a selected arc length range, or a selected section range.
6. Select the [period](Results,Producingresults.htm#ResultsPeriod).
7. For a [frequency domain](Dynamicanalysis.htm#FrequencyDomainDynamicAnalysis) simulation at [low frequency, combined linearisation](Generaldata,Frequencydomain.htm#FrequencyDomainSolutionFrequencies) solution frequencies, select the [frequency domain solve type](Results,Producingresults.htm#ResultsFrequencyDomainSolveType).
8. Select the [variable](Results,Selectingresults.htm).
9. For the frequency domain **extremes** range graph type, set the [storm duration](Results,Producingresults.htm#ResultsFrequencyDomainExtremeStatisticsStormDuration) required.
10. Click the **show** button.

Time domain range graphs are displayed in [graph windows](Graphs.htm) and they are updated during the simulation. You can therefore set up one or more graph windows at the start of a simulation and watch the graphs develop as the simulation progresses.

For both time and frequency domain analyses, when you reset the simulation the curves are removed but the graph windows remain. This means that you can adjust the model, re-run the simulation and the graphs are updated with the data from the new simulation. Graphs are automatically deleted if the object to which they refer is removed, for example by loading a new model.

### Range jump suppression
For time domain results, OrcaFlex applies [range jump suppression](Results,TimehistoryandXYgraphs.htm#RangeJumpSuppression) for range graphs of angles.

### Special considerations for lines that use line feeding
The behaviour of range graphs for lines that use [line feeding](Modellinglinefeeding.htm) depends upon the requested [period](Results,Producingresults.htm#ResultsPeriod):

1. The **static state** and **instantaneous value** periods are both associated with a single instant in time. Accordingly, results for nodes on the instantaneously [active line](Modellinglinefeeding.htm#FullLinevsActiveLine) are shown on the range graph. The arc lengths shown on the x-axis of the range graph correspond to the node [actual arc lengths](Modellinglinefeeding.htm#NodeArcLengths).
2. For any period that represents a time duration, e.g. **whole simulation** or a **specified period**, points are shown on the range graph for any node that remains at its [reference arc length](Modellinglinefeeding.htm#NodeArcLengths) for the whole of that duration. Results for nodes whose [actual arc length](Modellinglinefeeding.htm#NodeArcLengths) differs from its reference arc length during this time period are not shown because the arc length serves as an independent x-axis value that cannot be allowed to vary in the period over which the y-axis values are calculated.

## Cross-References
- [[Results,Producingresults.md|Results: Producing results]] -- result type, object, period, storm duration, frequency domain solve type
- [[Results,Selectingresults.md|Results: Selecting results]] -- variable selection
- [[Results,Statistics.md|Results: Statistics]] -- frequency domain statistics (MPM, std dev)
- [[Results,Spectraldensitygraphs.md|Results: Spectral density graphs]] -- result spectrum (used for freq domain std dev)
- [[Results,TimehistoryandXYgraphs.md|Results: Time history and XY graphs]] -- range jump suppression
- [[Dynamicanalysis,Timehistorysynthesis.md|Dynamic analysis: Time history synthesis]] -- synthesised time histories for freq domain
- [[Dynamicanalysis,Frequencydomainsolution.md|Frequency domain solution]] -- MPM statistics
- [[Linetypes,Limitsdata.md|Line type: Limits data]] -- allowable tension, minimum bend radius
- [[Linetypes,Stressdata.md|Line type: Stress data]] -- allowable stress
- [[Modellinglinefeeding.md|Modelling line feeding]] -- line feeding, reference/actual arc lengths, active line
- [[Turbineresults.md|Turbine results]] -- turbine blade results
- [[Codechecks.md|Code checks]] -- code check range graphs
- [[Graphs.md|Graphs]] -- graph window presentation
