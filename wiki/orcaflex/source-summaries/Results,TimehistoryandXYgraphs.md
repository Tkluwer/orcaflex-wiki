---
title: "Results: Time history and XY graphs"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Results,TimehistoryandXYgraphs.htm"
toc_path: "User interface|Results"
source_hash: "04833a6bcf4b50b6508f181be0044fcc47bd58a6.html"
topics: [results, time-history, XY-graph, graph, range-jump-suppression, spectral-density, empirical-cumulative-distribution, rainflow, exceedence-plot]
entities_referenced: ["Vessel"]
concepts_referenced: ["time-history-graph", "XY-graph", "range-jump-suppression", "PSD", "Fourier-transform", "empirical-cumulative-distribution", "exceedence-plot", "rainflow-half-cycle", "rainflow-associated-mean", "R-ratio", "serial-correlation", "spectral-smoothing"]
related_pages: ["Results,Producingresults.md", "Results,Selectingresults.md", "Results,Cyclehistograms.md", "Results,Rangegraphs.md", "Results,Spectraldensitygraphs.md", "Dynamicanalysis,Timehistorysynthesis.md", "Dynamicanalysis,Frequencydomainsolution.md", "Generaldata,Results.md", "Vesselresults.md", "Referencesandlinks.md", "Graphs.md"]
last_ingested: "2026-05-05"
---
# Results: Time history and XY graphs

## Summary
Time history graphs plot a single variable against time; XY graphs plot one time-dependent variable against another. These are the natural result of time domain simulation but can also be synthesised following frequency domain simulation. The page covers: the period selection mechanism, the process for obtaining each graph type, range jump suppression for angle variables (where OrcaFlex extends angle ranges to maintain continuity), obtaining spectral density graphs from any time history via the popup menu (using Fourier transform with smoothing), empirical cumulative distribution graphs (exceedence plots, with a warning about serial correlation), rainflow half-cycle empirical cumulative distribution graphs, and the rainflow associated mean table (reporting half-cycle range, associated mean value, and R ratio with full mathematical definitions).

## Key Content

### Overview
Time history graphs are of a single variable against time. XY graphs are of one time-dependent variable against another. These graphs are a natural result of [time domain simulation](Dynamicanalysis.htm#TimeDomainDynamicAnalysis), but it is also possible to [synthesise](Dynamicanalysis,Timehistorysynthesis.htm) them following [frequency domain simulation](Dynamicanalysis,Frequencydomainsolution.htm).

The [period](Results,Producingresults.htm#ResultsPeriod) of simulation covered by the graph is chosen from a list.

### To obtain a time history or XY graph:
1. Select the **time history** or **XY graph** [result type](Results,Producingresults.htm#ResultType).
2. Select the [object](Results,Producingresults.htm#ResultsObject).
3. Select the [period](Results,Producingresults.htm#ResultsPeriod).
4. For a [frequency domain](Dynamicanalysis.htm#FrequencyDomainDynamicAnalysis) simulation at [low frequency, combined linearisation](Generaldata,Frequencydomain.htm#FrequencyDomainSolutionFrequencies) solution frequencies, select the [frequency domain solve type](Results,Producingresults.htm#ResultsFrequencyDomainSolveType).
5. Select the [variable](Results,Selectingresults.htm). More than one variable can be selected for time histories.
6. Click the **show** button.

For XY graphs the steps 2 and 3 need to be done for both axes. Do this by clicking on one of the options labelled **X-axis** or **Y-axis**, which are located at the bottom of the results form, and then repeating steps 2 and 3.

### Range jump suppression
For time histories of angles, OrcaFlex chooses the angle's range so that the time history is continuous.

For example consider [vessel heading](Vesselresults.htm), which is normally reported in the range -180 degrees to +180 degrees. If the vessel's heading passes through 180 degrees then without range jump suppression the time history would be:

..., 179 degrees, 180 degrees, -179 degrees, ...

i.e. with a 360-degree jump. To avoid this jump OrcaFlex adds or subtracts multiples of 360 degrees to give the best continuation of the previous value. So in this example it adds 360 degrees to the -179 degrees value and hence reports:

..., 179 degrees, 180 degrees, 181 degrees, ...

This addition is valid since 181 degrees and -179 degrees are of course identical headings.

Note that this means that angle time history results can go outside the range -360 degrees to +360 degrees.

### Spectral density
From any time history graph generated from time domain simulation, you can use the popup menu to obtain the spectral density graph for that time history. The curve shown on the graph is the one-sided power spectral density (PSD) per unit time of the sampled time history, obtained using the Fourier transform. The fundamental frequency is specified on the [general data form](Generaldata,Results.htm#SpectralDensityFundamentalFrequency).

**Notes:** Using the Fourier transform to estimate the PSD inevitably introduces 'noise' or 'leakage' to the spectrum. To reduce the leakage the time history is partitioned into a number of overlapping periods. The PSDs are calculated for each period and then averaged to give the reported PSD which has the effect of **smoothing** the resulting PSD.

This smoothing technique is only applied if the time history duration and the sample count are of sufficient size.

### Empirical cumulative distribution
From any time history graph you can use the popup menu to obtain the empirical cumulative distribution graph for that time history. This graph shows what proportion of the samples in the time history are less than or equal to a given value.

These graphs are sometimes referred to as **exceedence plots**, since they can sometimes be used to estimate the probability that the variable will exceed a given value.

**Warning:** The samples in a time history are not independent. They have what is called 'serial correlation', which often affects the accuracy of statistical results based on them.

### Rainflow half-cycle empirical cumulative distribution
From any time history graph you can use the popup menu to obtain the rainflow half-cycle empirical cumulative distribution graph for that time history. The curve on this graph is produced in the following way:

1. The time history is analysed using the rainflow cycle-counting algorithm. For details of this algorithm see the paper by [Rychlik](Referencesandlinks.htm#Rychlik1987).
2. The rainflow algorithm produces a list of half-cycles associated with the time history. The empirical cumulative distribution of these half-cycles is then plotted.

### Rainflow associated mean
From any time history graph you can use the popup menu to obtain a table listing each rainflow half-cycle range, $\Yrange$, its associated mean value, $\Ymean$, and the corresponding R ratio, $R$.

The associated mean value is defined to be the mean of the two local turning points, $Y_1$ and $Y_2$, that were used to define the half-cycle range:
$$\begin{aligned}
    \Yrange &= Y_2 - Y_1 \\
    \Ymean &= \frac{Y_1 + Y_2}{2} \\
\end{aligned}$$

The R ratio is defined to be:
$$R =
    \begin{cases}
        \cfrac{\Ymin}{\Ymax} & \text{if $\Ymax \neq 0$} \\
        0 & \text{otherwise} \\
    \end{cases}$$

where
$$\begin{aligned}
    \Ymin &=
        \begin{cases}
            Y_1 & \text{if $|Y_1| \lt |Y_2|$} \\
            Y_2 & \text{otherwise} \\
        \end{cases} \\
    \Ymax &=
        \begin{cases}
            Y_2 & \text{if $|Y_1| \lt |Y_2|$} \\
            Y_1 & \text{otherwise} \\
        \end{cases} \\
\end{aligned}$$

## Cross-References
- [[Results,Producingresults.md|Results: Producing results]] -- result type, object, period, frequency domain solve type
- [[Results,Selectingresults.md|Results: Selecting results]] -- variable selection
- [[Results,Cyclehistograms.md|Results: Cycle histograms]] -- uses rainflow cycle-counting
- [[Results,Rangegraphs.md|Results: Range graphs]] -- range jump suppression for angles
- [[Results,Spectraldensitygraphs.md|Results: Spectral density graphs]] -- spectral density from popup menu
- [[Dynamicanalysis,Timehistorysynthesis.md|Dynamic analysis: Time history synthesis]] -- synthesised time histories for freq domain
- [[Dynamicanalysis,Frequencydomainsolution.md|Frequency domain solution]] -- frequency domain simulation
- [[Generaldata,Results.md|General data: Results]] -- spectral density fundamental frequency
- [[Vesselresults.md|Vessel results]] -- vessel heading (range jump example)
- [[Referencesandlinks.md|References and links]] -- Rychlik 1987 paper on rainflow algorithm
