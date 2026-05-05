---
title: "Results: Linked statistics"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Results,Linkedstatistics.htm"
toc_path: "User interface|Results"
source_hash: "95d49164ec783fa92b241b03e41df8c76b78f161.html"
topics: [results, linked-statistics, statistics, spreadsheet, time-domain, mean, standard-deviation, spectral-moments, bandwidth-parameter]
entities_referenced: ["Line"]
concepts_referenced: ["linked-statistics", "mean", "standard-deviation", "RMS", "up-crossing-period", "crest-period", "spectral-moments", "spectral-bandwidth"]
related_pages: ["Results,Producingresults.md", "Results,Selectingresults.md", "Results,Statistics.md", "Lineresults,Contact.md", "Environment,Dataforrandomwaves.md", "Dynamicanalysis.htm"]
last_ingested: "2026-05-05"
---
# Results: Linked statistics

## Summary
The linked statistics report relates a group of variables for a given object. For a specified group of variables and a specified period of simulation, OrcaFlex finds the minimum and maximum of each variable and reports these extreme values, the times they occurred, and the values that all the other variables took at those times. The report also includes mean ($\mu$), standard deviation ($\sigma$), RMS, mean up-crossing period ($T_z$), mean crest period ($T_c$), zeroth/second/fourth spectral moments ($m_0$, $m_2$, $m_4$), and spectral bandwidth parameter ($\epsilon$). Linked statistics reports are only available for time domain analyses.

## Key Content

### Overview
The linked statistics report relates a group of variables for a given object. For a specified group of variables and a specified period of simulation, OrcaFlex finds the minimum and maximum of each variable and reports these extreme values, the times they occurred and the values that all the other variables took at those times. Linked statistics reports are only available for [time domain](Dynamicanalysis.htm#TimeDomainDynamicAnalysis) analyses.

### Statistical parameters reported
The report also includes:

| Symbol | Description |
|--------|-------------|
| $\mu$ | mean |
| $\sigma$ | standard deviation |
| RMS | root mean square |
| $T_z$ | mean up-crossing period, estimated as the average time between successive up-crossings of the mean value $\mu$ |
| $T_c$ | mean crest period, estimated as the average time between successive local maxima |
| $m_0$ | zeroth [spectral moment](Environment,Dataforrandomwaves.htm#SpectralMoments), estimated as $\sigma^2$ |
| $m_2$ | second [spectral moment](Environment,Dataforrandomwaves.htm#SpectralMoments), estimated as $m_0 / T_z^2$ |
| $m_4$ | fourth [spectral moment](Environment,Dataforrandomwaves.htm#SpectralMoments) estimated as $m_2 / T_c^2$ |
| $\epsilon$ | spectral bandwidth parameter, estimated as $\left[ 1 - m_2^2/\left( m_0 m_4 \right) \right]^{1/2} = \left[ 1 - \left( T_c/T_z \right)^2 \right]^{1/2}$ |

### To obtain a linked statistics report:
1. Select the **linked statistics** [result type](Results,Producingresults.htm#ResultType).
2. Select the [object](Results,Producingresults.htm#ResultsObject).
3. Select the [period](Results,Producingresults.htm#ResultsPeriod).
4. Select the [variables](Results,Selectingresults.htm).
5. Click the **show** button.

The report is presented in a [spreadsheet](Spreadsheets.htm).

**Note:** Be careful when interpreting statistics of [line clearance](Lineresults,Contact.htm#LineResultsClearance) and [seabed clearance](Lineresults,Contact.htm#SeabedClearance), since these results are already minima -- the shortest distance to any other line and to any point on the seabed. For example, the maximum of line contact clearance will be the maximum value that the smallest clearance took during the period.

## Cross-References
- [[Results,Producingresults.md|Results: Producing results]] -- result type, object, period
- [[Results,Selectingresults.md|Results: Selecting results]] -- variable selection
- [[Results,Statistics.md|Results: Statistics]] -- standard statistics report
- [[Lineresults,Contact.md|Line results: Contact]] -- line clearance and seabed clearance results
- [[Environment,Dataforrandomwaves.md|Environment: Data for random waves]] -- spectral moments definition
- [[Dynamicanalysis.md|Dynamic analysis]] -- time domain analysis requirement
