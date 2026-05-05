---
title: "Results: Air gap report"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Results,Airgapreport.htm"
toc_path: "User interface|Results"
source_hash: "0319feee89f9e98c8dad616635ff203b6e39f998.html"
topics: [results, air-gap, report, vessel, spreadsheet, minimum-air-gap]
entities_referenced: ["Vessel"]
concepts_referenced: ["air-gap", "reporting-points", "sea-surface-global-Z"]
related_pages: ["Results,Producingresults.md", "Resultsmenu.md", "Vesselresults.md", "Vesseldata,Airgap.md", "Spreadsheets.md"]
last_ingested: "2026-05-05"
---
# Results: Air gap report

## Summary
The air gap report presents the minimum air gap at each reporting point on a vessel during a specified simulation period. Two tables are produced in a spreadsheet: one sorted in increasing order of air gap (smallest gap first), and one retaining the input data order of reporting points. For each point the report echoes the reporting point data (number, position, scaling factor) and reports the minimum air gap, the time at which that minimum was observed, and the associated values of reporting point and sea surface global Z.

## Key Content

### Overview
The air gap report presents the minimum [air gap](Vesselresults.htm#AirGap) at each of the [reporting points](Vesseldata,Airgap.htm) during the specified simulation period. To obtain an air gap report:

1. Select **air gap report** on the **select results** form.
2. Select a vessel.
3. Select the [period](Results,Producingresults.htm#ResultsPeriod) required.
4. Click the **show** button.

### Report Output
The report is presented in a [spreadsheet](Spreadsheets.htm). Two tables are produced. Both tables report the minimum air gap *over time* for each specified reporting point. The first table is reported in increasing order of air gap, so the smallest gap observed at any reporting point occupies the first row in this first table. The second table retains the order of reporting points from your input data.

For each point, the values reported fall into two categories:

### Reporting point data
The number, position and scaling factor from the reporting point are echoed in the output table.

### Air gap results
The minimum [air gap](Vesselresults.htm#AirGap) at the reporting point during the specified simulation period. The time at which this minimum was observed, and the associated values of reporting point and sea surface global Z are also noted.

## Cross-References
- [[Results,Producingresults.md|Results: Producing results]] -- period selection and select results form
- [[Vesselresults.md|Vessel results]] -- air gap definition
- [[Vesseldata,Airgap.md|Vessel data: Air gap]] -- reporting points
- [[Spreadsheets.md|Spreadsheets]] -- spreadsheet window presentation
