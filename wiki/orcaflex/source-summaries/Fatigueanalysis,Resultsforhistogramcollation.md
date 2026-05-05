---
title: "Fatigue analysis: Results for histogram collation"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Fatigueanalysis,Resultsforhistogramcollation.htm"
toc_path: "Fatigue analysis"
source_hash: "985b0803a6bdebcfa11ca5687218307d6f835a91.html"
topics: ["fatigue analysis", "results", "histograms", "cycle histograms", "rainflow", "cycle counting", "spreadsheet", "export"]
entities_referenced: ["Line"]
concepts_referenced: ["cycle histograms", "histogram collation", "rainflow cycle counting", "exposure time", "combined cycles", "cycle rates", "histogram bins", "cross section position"]
related_pages: ["Fatigueanalysis,Analysisdata.md", "Fatigueanalysis,Data.md", "Fatigueanalysis,Loadcasesdataforrainflowanalysis.md", "Fatigueanalysis,Resultsfordamagebasedmethods.md", "Results,Cyclehistograms.md", "Lineresults.md", "Spreadsheets.md"]
last_ingested: "2026-05-05"
---
# Fatigue analysis: Results for histogram collation

## Summary
This page describes the results output for the histogram collation method. Results are presented both graphically (as cycle histograms at user-selected arc lengths and cross-section positions) and in spreadsheet tables (combined cycle rates across all load cases and per-load-case sheets with environmental data). Histogram graphs can be displayed for individual load cases or combined over all load cases, with exposure-time-weighted combination. The output can be customised to control which tables are generated and how bins and cycle rates are reported.

## Key Content

Fatigue results are presented in a separate window, in both graphical and tabular form.

### Results graphs

The results graphs display the cycle histograms for the selected variable. Each histogram is presented at a specific result point, which you define by selecting the arc length and, if applicable, the cross section position.

Histograms can be displayed for individual load cases, or combined over all load cases. In the latter case, the cycle rates are combined accounting for the relative exposure times of each load case.

### Results tables

The results tables presents this same information in a spreadsheet containing a number of pages: a sheet for **combined** cycle rates, and one for each **load case**. The latter also include general information, such as the environmental data that applied to that load case.

#### Saving and printing

You can save the results by exporting the spreadsheet, as an Excel sheet or plain text. The results can be printed directly from OrcaFlex, but for more control we recommend that you export them in Excel format and then print from Excel.

### Customising results output

The tabular results output can be customised using the options on the **results** page of the main fatigue form.

#### Output load case tables

You can choose to omit the individual load case sheets from the fatigue results. This can significantly reduce the time and memory required to generate the results tables.

#### Histogram cycle units

Cycles may be reported per hour, per day or per year.

#### Histogram bin reported as

The location of each histogram bin is reported as either the upper endpoint or the midpoint.

## Cross-References
- [[Fatigueanalysis,Analysisdata.md|Analysis data]] -- histogram variable, histogram bin size
- [[Fatigueanalysis,Data.md|Data]] -- histograms damage calculation method
- [[Fatigueanalysis,Loadcasesdataforrainflowanalysis.md|Load cases data for rainflow analysis]] -- exposure time
- [[Fatigueanalysis,Resultsfordamagebasedmethods.md|Results for damage based methods]]
- [[Results,Cyclehistograms.md|Cycle histograms]]
- [[Lineresults.md|Line results]] -- cross section position (r, theta)
- [[Spreadsheets.md|Spreadsheets]] -- export and print functionality
