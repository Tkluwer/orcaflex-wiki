---
title: "Post-processing: Time history and related commands"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Post-processing,Timehistoryandrelatedcommands.htm"
toc_path: "Automation|Post-processing"
source_hash: "c505f4c8f0a831e497a7becc3f554540f0ad4665.html"
topics: [post-processing, spreadsheet, time-history, statistics, rainflow, rayleigh, cycle-histogram]
entities_referenced: [OrcaFlex spreadsheet]
concepts_referenced: [time-history, sample-times, statistics, linked-statistics, rayleigh-extremes, rainflow, empirical-distribution, cycle-histogram, static-result, frequency-domain, synthesized-time-history]
related_pages: ["Post-processing,OrcaFlexspreadsheet.md", "Post-processing,Instructionformat.md", "Results,TimehistoryandXYgraphs.md", "Results,Linkedstatistics.md", "Results,Extremevaluestatisticsresults.md", "Results,Cyclehistograms.md"]
last_ingested: "2026-05-05"
---
# Post-processing: Time history and related commands

## Summary
This page documents the complete set of time history and time-history-derived post-processing commands. It covers: Sample times, Time history, basic statistics (Min, Max, Mean, Standard deviation), Linked statistics, Rayleigh extremes (most probable maximum and extreme value with risk factor), empirical distribution and rainflow cycle analysis commands, cycle histograms, rainflow associated mean, R ratio, and static result. For each command, the page defines output format and parameter specifications in the additional data column.

## Key Content

### Sample times
Returns the time values for time history results as a column of $N$ numbers, where $N$ is the number of log samples in the specified simulation period. Output cell specifies the top cell.

For frequency domain simulations, sample times are generated for the specified period with the sample interval from the general data form results tab.

### Time history
Returns time history values of the given variable as a column of $N$ numbers, matching Sample times output size.

For frequency domain simulations, a synthesized time history is returned. The number of samples depends on the period range and frequency domain result sample interval.

### Min, Max, Mean, Standard deviation
Each returns a single number for the specified variable during the specified simulation period. Standard deviation can be abbreviated to Std dev.

### Linked statistics
Outputs the same information as the linked statistics command on the OrcaFlex results form. The variable column should contain result names separated by commas.

### Rayleigh extremes
Outputs extreme value statistics analysis results: most probable maximum (MPM) and extreme value with risk factor.

Parameters in additional data column, separated by semicolons:
```
StormDuration=3; RiskFactor=1; ExtremesToAnalyse=Upper tail
```

- **StormDuration**: in hours (default: 3)
- **ExtremesToAnalyse**: default: Upper tail
- **RiskFactor**: percentage. If omitted, extreme value with risk factor is not output.

Both StormDuration and ExtremesToAnalyse can be omitted.

### Empirical distribution, Rainflow half cycles, Rainflow half cycle count
Extract empirical distribution and rainflow half-cycle results for the given variable.

### Cycle histograms
Extracts the cycle histogram of rainflow cycle counts. Additional data format:
```
BinSize=1.25; BinY=Percent
```

**BinSize** and **BinY** can be omitted. Default: auto bin size, count format (`BinY=Count`). Alternative: `BinY=Percent` for percentage reporting.

### Rainflow associated mean
Extracts the rainflow associated mean for each half-cycle range in the time history.

### R ratio
Extracts the R ratio for each half-cycle range in the time history.

### Static result
Returns the value of the given variable in the static configuration.

## Cross-References
- [[Post-processing,OrcaFlexspreadsheet.md|OrcaFlex spreadsheet]]
- [[Post-processing,Instructionformat.md|Instruction format]] -- additional data and period columns
- [[Results,TimehistoryandXYgraphs.md|Time history and XY graphs]] -- OrcaFlex results
- [[Results,Linkedstatistics.md|Linked statistics]]
- [[Results,Extremevaluestatisticsresults.md|Extreme value statistics]]
- [[Results,Cyclehistograms.md|Cycle histograms]]
