---
title: "Results: Instantaneous value tables"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Results,Instantaneousvaluetables.htm"
toc_path: "User interface|Results"
source_hash: "0c0bc9ebd6dd25805495c2c27da355698647f73e.html"
topics: [results, instantaneous-value, tables, spreadsheet, static-results, time-history]
entities_referenced: []
concepts_referenced: ["instantaneous-value", "replay-time", "static-state", "frequency-domain-solve-type"]
related_pages: ["Results,Producingresults.md", "Results,Selectingresults.md", "Results,Staticstatetables.md", "Spreadsheets.md"]
last_ingested: "2026-05-05"
---
# Results: Instantaneous value tables

## Summary
Instantaneous value results tables report the values of variables at the instantaneous calculation state, or the active replay time. When a replay is active, the results are reported for the active replay time. Otherwise the results are for the latest simulated time, or the static state. This result type provides a snapshot-in-time view. Variables can be appended to existing instantaneous value results windows using a CTRL+click mechanism, allowing a single window to show results for different objects and points on the same object.

## Key Content

### Overview
Instantaneous value results tables report the values of variables at the instantaneous calculation state, or the active replay time. When a replay is active, the results are reported for the active replay time. Otherwise the results are for the latest simulated time, or the static state.

### To obtain instantaneous value results tables:
1. Select the **static result / time history** [result type](Results,Producingresults.htm#ResultType).
2. Select the [object](Results,Producingresults.htm#ResultsObject).
3. Select the **instantaneous value** [period](Results,Producingresults.htm#ResultsPeriod).
4. For a [frequency domain](Dynamicanalysis.htm#FrequencyDomainDynamicAnalysis) simulation at [low frequency, combined linearisation](Generaldata,Frequencydomain.htm#FrequencyDomainSolutionFrequencies) solution frequencies, select the [frequency domain solve type](Results,Producingresults.htm#ResultsFrequencyDomainSolveType).
5. Select the [variable](Results,Selectingresults.htm). More than one variable can be selected.
6. Click the **show** button.

### Appending variables to existing windows
New variables can be appended to existing instantaneous value results windows, as follows:

1. Select the spreadsheet window to which you want to append, by clicking on it.
2. Then open the select results form and select the variables that you want to append.
3. Then hold the CTRL key down and click the **show** button.

This makes it possible to have a single window showing results for different objects and also for different points on the same object.

## Cross-References
- [[Results,Producingresults.md|Results: Producing results]] -- result type, object, period, and frequency domain solve type selection
- [[Results,Selectingresults.md|Results: Selecting results]] -- variable selection
- [[Results,Staticstatetables.md|Results: Static state tables]] -- companion result type for static state
- [[Dynamicanalysis.md|Dynamic analysis]] -- frequency domain simulation reference
- [[Generaldata,Frequencydomain.md|General data: Frequency domain]] -- solution frequencies
