---
title: "Results: Statistics"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Results,Statistics.htm"
toc_path: "User interface|Results"
source_hash: "2e8aba6a68d5188da2534d03dfc11023ed018512.html"
topics: [results, statistics, spreadsheet, time-domain, frequency-domain, standard-deviation, MPM, spectral-moments, bandwidth, regular-wave, random-wave]
entities_referenced: ["Line"]
concepts_referenced: ["statistics-report", "time-domain-statistics", "frequency-domain-statistics", "most-probable-maximum", "standard-deviation", "spectral-moments", "spectral-bandwidth", "zero-up-crossing-period", "crest-period", "result-amplitude", "result-phase", "process-components", "wave-frequency-solve", "low-frequency-solve", "static-value"]
related_pages: ["Results,Producingresults.md", "Results,Selectingresults.md", "Results,Linkedstatistics.md", "Results,Spectraldensitygraphs.md", "Lineresults,Contact.md", "Dynamicanalysis,Frequencydomainsolution.md", "Dynamicanalysis.htm", "Wavetheory.md", "Spreadsheets.md"]
last_ingested: "2026-05-05"
---
# Results: Statistics

## Summary
The statistics report provides statistical analysis of simulation results in a spreadsheet, available for both time domain and frequency domain analyses. For time domain, it reports min/max values and their times, mean, and standard deviation for successive simulation intervals (stages or wave periods). For frequency domain with random waves, it reports static value, standard deviation, most probable maximum (MPM), mean periods of zero up-crossings and crests, spectral moments (0th through 4th), and spectral bandwidth. For regular waves, it reports static value, standard deviation (from amplitude), and result amplitude and phase. A components page reports complex-valued results process components. A warning is given about interpreting statistics of already-minimised results like line clearance and seabed clearance.

## Key Content

### To obtain a statistics report:
1. From the select results form, select the **statistics** result type.
2. For a [frequency domain](Dynamicanalysis.htm#FrequencyDomainDynamicAnalysis) simulation at [low frequency, combined linearisation](Generaldata,Frequencydomain.htm#FrequencyDomainSolutionFrequencies) solution frequencies, select the [frequency domain solve type](Results,Producingresults.htm#ResultsFrequencyDomainSolveType).
3. Select the object and the variables of interest (see [producing results](Results,Producingresults.htm)).
4. For frequency domain simulations, set the [storm duration](Results,Producingresults.htm#ResultsFrequencyDomainExtremeStatisticsStormDuration).
5. Click the **show** button.

The report is presented in a [spreadsheet](Spreadsheets.htm) and is available for both [time domain](Dynamicanalysis.htm#TimeDomainDynamicAnalysis) and [frequency domain](Dynamicanalysis.htm#FrequencyDomainDynamicAnalysis) analyses.

## Time domain statistics

1. The minimum and maximum values and the simulation times when they occurred.
2. The mean and standard deviation (i.e. the root mean square about the mean).

These statistics are reported for successive intervals of the simulation. If the **statistics by wave period** option is selected, then these intervals correspond to wave periods; otherwise they are the stages of the simulation.

**Note:** Be careful when interpreting statistics of [line clearance](Lineresults,Contact.htm#LineResultsClearance) and [seabed clearance](Lineresults,Contact.htm#SeabedClearance), since these results are already minima -- the shortest distance to any other line and to any point on the seabed. For example, the maximum of line contact clearance will be the maximum value that the smallest clearance took during the period.

## Frequency domain statistics

### Statistics page

If a [random wave](Wavetheory.htm) analysis has been performed, results available are:

1. The static value, calculated from the static state of the model, about which the dynamic part of the result is assumed to be a zero-mean stationary Gaussian process.
2. The [standard deviation](Dynamicanalysis,Frequencydomainsolution.htm#Statistics) of the result process.
3. The [most probable maximum](Dynamicanalysis,Frequencydomainsolution.htm#Statistics) (MPM) of the *dynamic* part of the result process occurring in the [storm duration](Results,Producingresults.htm#ResultsFrequencyDomainExtremeStatisticsStormDuration), i.e. to find the total most probable maximum and minimum values the MPM must be added to and subtracted from the static value, respectively.
4. The [mean period of zero up-crossings](Dynamicanalysis,Frequencydomainsolution.htm#Statistics), $T_z$.
5. The [mean period of crests](Dynamicanalysis,Frequencydomainsolution.htm#Statistics), $T_c$.
6. The 0th, 1st, 2nd, 3rd and 4th [moments](Dynamicanalysis,Frequencydomainsolution.htm#Statistics) of the spectral density.
7. The [spectral bandwidth](Dynamicanalysis,Frequencydomainsolution.htm#Statistics), $\epsilon$, of the result process.

If a [regular](Wavetheory.htm) wave analysis has been performed, results available are:

1. The static value, calculated from the static state of the model.
2. The standard deviation of the result, calculated from the amplitude, $a_r$, of the result as $\sigma_r = a_r / \sqrt{2}$.
3. The result amplitude and phase, reported as a lag from the wave elevation at the model's global origin.

**Note:** For a regular wave analysis the loading is defined by a *single* regular wave, and because frequency domain results are [calculated](Dynamicanalysis,Frequencydomainsolution.htm) by applying a series of linear transforms, the result is a single harmonic. Hence the amplitude of the result is well-defined.

### Components page

This page reports an array of complex valued results process components defined as:

1. **Process index**, identifies the independent process in which this component is contained. All components with the same index are from the same independent process. The lowest index value is always one.
2. **Process type**, identifies the type of independent process in which this component is contained. It can be either wave, wind, wave drift, or LF identifier. The LF identifier type is non-physical and is only added after a solve at [low frequency, combined linearisation](Generaldata,Frequencydomain.htm#FrequencyDomainSolutionFrequencies) solution frequencies, if the number of wave frequency components is equal to the number of low frequency components. This ensures that the OrcFxAPI can uniquely determine the solve type based on the number of process components.
3. **Component frequency**, is the temporal frequency the results process component is centred on.
4. **Component lower bound and upper bound**, define the temporal frequency interval represented by the discrete component.
5. **Re** and **Im**, are the real and imaginary parts of the complex result process component, $z_i$. The results process component is a harmonic with amplitude $\sqrt{2}|z_i|$ and phase lead $\arg(z_i)$.

The phase definition is dependent on the process type:

1. For the wave process type, it is the phase lead relative to the wave component's crest at the global origin.
2. For the wind process type, it is the phase lead relative to the wind component's peak velocity.
3. For the wave drift process type, it does not define the phase lead relative to some physical feature of the environmental system, unlike the other process types. However, it allows the phase lead of the different results (or the same result at different model coordinates) to be defined relative to each other.

## Cross-References
- [[Results,Producingresults.md|Results: Producing results]] -- result type, frequency domain solve type, storm duration
- [[Results,Selectingresults.md|Results: Selecting results]] -- variable selection
- [[Results,Linkedstatistics.md|Results: Linked statistics]] -- related statistics report format
- [[Results,Spectraldensitygraphs.md|Results: Spectral density graphs]] -- spectral density (basis for moments)
- [[Lineresults,Contact.md|Line results: Contact]] -- line clearance and seabed clearance
- [[Dynamicanalysis,Frequencydomainsolution.md|Frequency domain solution]] -- MPM, standard deviation, moments, bandwidth
- [[Dynamicanalysis.md|Dynamic analysis]] -- time domain and frequency domain
- [[Wavetheory.md|Wave theory]] -- random and regular wave types
- [[Generaldata,Frequencydomain.md|General data: Frequency domain]] -- solution frequencies
