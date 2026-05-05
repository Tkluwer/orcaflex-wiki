---
title: "Results: Cycle histograms"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Results,Cyclehistograms.htm"
toc_path: "User interface|Results"
source_hash: "c91fea34cbe4456dbec7d92c3aca8ba350f6f138.html"
topics: [results, cycle-histogram, rainflow, cycle-counting, histogram, graph]
entities_referenced: []
concepts_referenced: ["rainflow-cycle-counting", "half-cycles", "full-cycles", "bin-size", "cycle-histogram"]
related_pages: ["Results,Producingresults.md", "Results,Selectingresults.md", "Results,TimehistoryandXYgraphs.md"]
last_ingested: "2026-05-05"
---
# Results: Cycle histograms

## Summary
Cycle histogram graphs plot a histogram of rainflow cycle counts for selected results. The process extracts a time history for the specified variable and period, cycle-counts it using the rainflow algorithm (producing half-cycles), bins the half-cycles, and divides the half-cycle counts by two to give full cycle counts. The histogram display can be customised via an options panel to toggle between counts/percentages and to set the bin size.

## Key Content

### Methodology
These graphs plot a histogram of the rainflow cycle counts for the selected result, generated as follows:

1. A time history is extracted for the specified variable and period.
2. This time history is cycle-counted using the rainflow cycle-counting algorithm which produces a list of half-cycles.
3. The half-cycles are binned.
4. Finally, the half-cycle counts are divided by two to give full cycle counts.

### To obtain a cycle histogram:
1. Select the **cycle histogram** [result type](Results,Producingresults.htm#ResultType).
2. Select the [object](Results,Producingresults.htm#ResultsObject).
3. Select the [period](Results,Producingresults.htm#ResultsPeriod).
4. Select the [variable](Results,Selectingresults.htm). More than one variable can be selected.
5. Choose whether to report the cycles as counts or as percentages of the total number of cycles. Note that this can also be specified on the options panel of the histogram as described below.
6. Click the **show** button.

### Cycle histogram options
The histogram display can be customised from the options panel which can be opened by clicking on the arrow in the bottom right of the window.

The options panel allows you to choose between reporting the cycles as counts or as percentages. You can also modify the bin size. A value of ~ means that OrcaFlex chooses a default bin size based on the range of the data and the total number of cycles.

## Cross-References
- [[Results,Producingresults.md|Results: Producing results]] -- result type, object, and period selection
- [[Results,Selectingresults.md|Results: Selecting results]] -- variable selection
- [[Results,TimehistoryandXYgraphs.md|Results: Time history and XY graphs]] -- time history extraction used as basis
