---
title: "Results: Producing results"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Results,Producingresults.htm"
toc_path: "User interface|Results"
source_hash: "8c0e23dfc8efc00f2ce8d58b74c4ec7a486eb3ae.html"
topics: [results, select-results, result-type, period, object, logging, spike-logging, simulation-log, frequency-domain, time-domain, restart-analysis]
entities_referenced: ["Line", "Vessel", "6DBuoy", "Constraint", "Turbine", "Winch", "Link", "MorisonElement", "Support"]
concepts_referenced: ["result-type", "result-period", "static-state", "instantaneous-value", "simulation-log-file", "target-sample-interval", "spike-logging", "inadequate-segmentation", "frequency-domain-solve-type", "storm-duration", "results-object", "ramp-times", "restart-parent-models"]
related_pages: ["Resultsmenu.md", "Toolbar.md", "Results,Selectingresults.md", "Results,Staticstatetables.md", "Results,Instantaneousvaluetables.md", "Results,Summary.md", "Results,Statistics.md", "Results,Linkedstatistics.md", "Results,Extremevaluestatisticsresults.md", "Results,Lineclashingreport.md", "Results,Airgapreport.md", "Results,TimehistoryandXYgraphs.md", "Results,Cyclehistograms.md", "Results,Rangegraphs.md", "Results,Spectraldensitygraphs.md", "Results,Spectralresponsegraphs.md", "Generaldata,Logging.md", "Generaldata,Results.md", "Generaldata,Dynamics.md", "Restartanalyses.md", "Spreadsheets.md", "Linetheory,Treatmentofcompression.md"]
last_ingested: "2026-05-05"
---
# Results: Producing results

## Summary
This is the central page for the select results form, the gateway to all OrcaFlex results. It details each control on the form: result type (text tables: static state, instantaneous value, summary, statistics, linked statistics, extreme value statistics, line clashing reports, air gap reports; or graphs: time histories, cycle histograms, range graphs, XY graphs, spectral density graphs, spectral response graphs), object selection (with object-specific requirements for each object type), period selection (stages, whole simulation, specified period, latest wave, static state, instantaneous value), restart parent model inclusion, variable selection, frequency domain solve type, and storm duration. It also explains the simulation log file mechanism -- including target sample interval and spike logging -- and the inadequate segmentation warning.

## Key Content

### The select results form
You can access results by either clicking on the select results button on the [toolbar](Toolbar.htm) or by using the [select results](Resultsmenu.htm) menu item; the select results form then appears. There is a **keep open** switch on the form's popup menu, which allows you to choose whether the form automatically closes when you select a result, or alternatively stays open (and on top) until you explicitly close it. If the values of a graph are required in text form then click the **values** button -- this gives the values in a [spreadsheet](Spreadsheets.htm) window.

The select results form allows you to select the results you want by specifying:

### Result type
This option allows you to select which of the various types of results output you require. Results are available as text tables ([static state](Results,Staticstatetables.htm), [instantaneous value](Results,Instantaneousvaluetables.htm), [summary results](Results,Summary.htm), [statistics](Results,Statistics.htm), [linked statistics](Results,Linkedstatistics.htm), [extreme value statistics](Results,Extremevaluestatisticsresults.htm), [line clashing reports](Results,Lineclashingreport.htm) or [air gap reports](Results,Airgapreport.htm)) or as graphs ([time histories](Results,TimehistoryandXYgraphs.htm), [cycle histograms](Results,Cyclehistograms.htm), [range graphs](Results,Rangegraphs.htm), [XY graphs](Results,TimehistoryandXYgraphs.htm), [spectral density graphs](Results,Spectraldensitygraphs.htm) or [spectral response graphs](Results,Spectralresponsegraphs.htm)). The types of results available depend on the current [model state](Modelstates.htm) and the [solution method](Generaldata,Dynamics.htm).

### Object
The object for which you want results.

1. For the [environment](Environment,Results.htm) you must specify the global X,Y,Z coordinates of the **position** for which you want results. For sea surface elevation, velocity and acceleration results there is also an option to specify that the results should be affected by the presence of a [disturbance vessel](Vesseltypes,SeastatedisturbanceRAOs.htm#SeaStateDisturbanceVessels).
2. For [vessels](Vessels.htm), [6D buoys](6Dbuoys.htm), [constraints](Constraints.htm) and [turbines](Turbines.htm), the translational position, velocity and acceleration results are reported at a user-specified **position** on the object. For [vessels](Vessels.htm) and [6D buoys](6Dbuoys.htm), sea state results are reported at this position. The coordinates of this position are specified in [object local coordinates](Coordinatesystems.htm).
3. For [vessel](Vessels.htm) air gap results, you must specify a [sea surface scaling factor](Vesselresults.htm#AirGap).
4. For [6D buoys](6Dbuoys.htm) that have [wings](6Dbuoys,Wings.htm) attached, results for the buoy and for each wing are available separately.
5. For [lines](Lines.htm) you must specify the [arc length along the line, and possibly other information](Lineresults.htm).
6. For [winch](Winches.htm) connection force results you must specify the connection number.
7. For [support](Supports,Modelling.htm) results you must specify the [support index, and for some results, the supported line](Vesselresults.htm#SupportResults).
8. For [Morison element](Morisonelements.htm) results you must specify the [element index, and for some results, the arc length](Vesselresults.htm#MorisonElementResults).
9. For [turbine](Turbines.htm) blade results you must specify the [blade number and, for some results, the position on that blade at which you want the result reported](Turbineresults.htm#TurbineBladeResults).
10. For [turbine](Turbines.htm) clearance results you must specify the line to measure clearance from.

### Period
For some result types you must specify the period of the simulation to be included. This can be:

1. One of the numbered **stages** of the simulation. If the model **is not** a [restart analysis](Restartanalyses.htm) and the [ramp times](Generaldata,Analysis.htm#AnalysisRampStartTime) are default, then the first stage of simulation is labelled as **Build-up**.
2. The **whole simulation**.
3. A **specified period**, defined by a start and end time. These time values can be set to ~ which is interpreted as *simulation start time* and *simulation finish time* respectively.
4. The **latest wave** (only available for regular wave simulations) which is defined to be the wave period immediately preceding the latest simulation time.
5. The **static state** period.
6. The **instantaneous value** period gives results at the instantaneous calculation state, or the active replay time. When a replay is active, the results are reported for the active replay time. Otherwise the results are for the latest simulated time, or the static state.

### Include restart parent models
For [restart analyses](Restartanalyses.htm), if this option is checked, results from the selected restart parent models are [collated](Restartanalyses.htm#RestartsResults).

This option is only available for certain results types: [time histories](Results,TimehistoryandXYgraphs.htm), [cycle histograms](Results,Cyclehistograms.htm), [range graphs](Results,Rangegraphs.htm) and [XY graphs](Results,TimehistoryandXYgraphs.htm).

### Variable
The desired [variable(s)](Results,Selectingresults.htm).

Definitions of the results can be obtained by selecting them in the variable list box and then pressing F1.

### Frequency domain solve type
Following a [frequency domain](Dynamicanalysis.htm#FrequencyDomainDynamicAnalysis) simulation at [low frequency, combined linearisation](Generaldata,Frequencydomain.htm#FrequencyDomainSolutionFrequencies) solution frequencies, this option determines whether the selected results are reported for the wave frequency solve or the low frequency solve.

### Frequency domain extreme statistics storm duration
The storm duration for which the [most probable maximum](Dynamicanalysis,Frequencydomainsolution.htm#Statistics) is reported after conducting a [frequency domain](Dynamicanalysis.htm#FrequencyDomainDynamicAnalysis) simulation.

## Logging for time domain results

The results tables are taken directly from the current state of the model. All the other results are derived from the simulation log file which OrcaFlex creates automatically when a simulation is run. As the simulation progresses, OrcaFlex samples the variables for each object at regular intervals and stores the sampled values in the log file. All time histories, statistics and range graphs are derived from the simulation log file.

You can control the time resolution of the results by setting the [target sample interval](Generaldata,Logging.htm) data item on the general data form. This must be done **before** the simulation is started. Decreasing the sample interval will improve the time resolution of the results (and increase the number of samples taken). However, because more samples are taken this will also increase the size of the simulation file that is created.

## Spike logging

A special algorithm is used for logging time domain results that tend to vary rapidly to ensure that any spikes that may occur between samples are recorded. We refer to this algorithm as spike logging. The following variables are spike logged:

1. **Line results**: Effective tension, torque, clash force, clash energy, solid contact force, end force results and vortex force results. In addition other results which are derived from these quantities are effectively spike logged by association. Such variables include wall tension, normalised tension, direct tensile strain, ZZ strain, worst ZZ strain, direct tensile stress, von Mises stress, max von Mises stress and ZZ stress.
2. **Link results** and **winch results**: Tension and velocity.
3. **Solid results**: Contact force magnitude.
4. **General results**: Implicit solver iteration count and implicit solver time step.

OrcaFlex monitors spike logged variables at every time step and notes the maximum and minimum values that they took since the last log sample. Then, when it is time to take the next log sample, OrcaFlex does not necessarily log the instantaneous value at the time the sample is taken. Instead it logs in such a way that it records *both* the minimum and maximum value that the variable took during the previous log interval.

How does OrcaFlex record both the maximum and minimum when it is only logging one new sample value? The answer is that as well as (potentially) modifying the new sample OrcaFlex also modifies (if necessary) the *previous* log sample, which has already been written, but which can be updated.

For example, let the previous sample (already logged) be $X_1$ at sample time $T_1$ and the new instantaneous value be $X_2$ at new sample time $T_2$, and suppose for simplicity that $X_1 \lt X_2$. Also suppose that, in between times $T_1$ and $T_2$, the variable $X$ took a minimum of $X_{\mathrm{min}}$ and a maximum of $X_{\mathrm{max}}$. Then, if $X_{\mathrm{min}} \lt X_1$ and $X_{\mathrm{max}} \gt X_2$, OrcaFlex changes the previous sample from $X_1$ to $X_{\mathrm{min}}$ and the new sample from $X_2$ to $X_{\mathrm{max}}$.

What if the previously logged sample $X_1$ was already recording a maximum spike from the previous log interval? In that case OrcaFlex cannot change the previous sample to $X_{\mathrm{min}}$, since that would lose the recording of that previous spike. To cover this situation, OrcaFlex keeps track of which samples are recording a maximum and which are recording a minimum. If $X_1$ was already recording a maximum (from the previous log interval) then we cannot now use it to record a minimum, so OrcaFlex instead leaves the previous sample recording $X_{\mathrm{max}}$ and uses the *new* sample to record $X_{\mathrm{min}}$.

The algorithm is rather complex, but the net effect is:

1. No spikes are missed, i.e. all minima and maxima are recorded.
2. A spike might be reported up to one log sample interval away from when it actually occurred.
3. The maximum from one log interval might be combined with the maximum from the next log interval and recorded as a single maximum (the larger) at the intervening sample point.

## Inadequate segmentation warning

If any lines have, during the simulation, gone into greater compression than their [segment Euler load](Linetheory,Treatmentofcompression.htm) then a warning note is added to the select results form. Such lines are marked with the symbol section-sign in the [object list](#ResultsObject). Usually this means that finer segmentation is needed in some sections of these lines in order to model compression adequately.

## Cross-References
- [[Resultsmenu.md|Results menu]] -- select results menu item
- [[Toolbar.md|Toolbar]] -- select results toolbar button
- [[Results,Selectingresults.md|Results: Selecting results]] -- variable selection detail
- [[Results,Staticstatetables.md|Results: Static state tables]] -- static state result type
- [[Results,Instantaneousvaluetables.md|Results: Instantaneous value tables]] -- instantaneous value result type
- [[Results,Summary.md|Results: Summary]] -- summary results
- [[Results,Statistics.md|Results: Statistics]] -- statistics result type
- [[Results,Linkedstatistics.md|Results: Linked statistics]] -- linked statistics
- [[Results,Extremevaluestatisticsresults.md|Results: Extreme value statistics]] -- extreme value statistics
- [[Results,Lineclashingreport.md|Results: Line clashing report]] -- line clashing report
- [[Results,Airgapreport.md|Results: Air gap report]] -- air gap report
- [[Results,TimehistoryandXYgraphs.md|Results: Time history and XY graphs]] -- time history and XY graphs
- [[Results,Cyclehistograms.md|Results: Cycle histograms]] -- cycle histograms
- [[Results,Rangegraphs.md|Results: Range graphs]] -- range graphs
- [[Results,Spectraldensitygraphs.md|Results: Spectral density graphs]] -- spectral density graphs
- [[Results,Spectralresponsegraphs.md|Results: Spectral response graphs]] -- spectral response graphs
- [[Generaldata,Logging.md|General data: Logging]] -- target sample interval
- [[Generaldata,Results.md|General data: Results]] -- general results (spike logged)
- [[Restartanalyses.md|Restart analyses]] -- restart parent model collation
- [[Spreadsheets.md|Spreadsheets]] -- spreadsheet window presentation
- [[Linetheory,Treatmentofcompression.md|Line theory: Treatment of compression]] -- segment Euler load
- [[Dynamicanalysis.md|Dynamic analysis]] -- solution method reference
- [[Dynamicanalysis,Frequencydomainsolution.md|Frequency domain solution]] -- MPM and frequency domain statistics
- [[Generaldata,Analysis.md|General data: Analysis]] -- ramp times
- [[Generaldata,Frequencydomain.md|General data: Frequency domain]] -- solution frequencies
