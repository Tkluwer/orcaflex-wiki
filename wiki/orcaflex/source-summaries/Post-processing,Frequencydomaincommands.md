---
title: "Post-processing: Frequency domain commands"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Post-processing,Frequencydomaincommands.htm"
toc_path: "Automation|Post-processing"
source_hash: "e8cd4d0bd3e2e9d2768f1b54d51e26ca9176e673.html"
topics: [post-processing, spreadsheet, frequency-domain, statistics, range-graphs]
entities_referenced: [OrcaFlex spreadsheet]
concepts_referenced: [frequency-domain, post-processing, statistics, storm-duration, most-probable-maximum, range-graphs, spectral-components]
related_pages: ["Post-processing,OrcaFlexspreadsheet.md", "Post-processing,Instructionformat.md", "Post-processing,Rangegraphcommands.md", "Results,Statistics.md", "Results,Rangegraphs.md"]
last_ingested: "2026-05-05"
---
# Post-processing: Frequency domain commands

## Summary
This page documents the four frequency domain post-processing commands available in the OrcaFlex spreadsheet, which apply to frequency domain dynamic simulations only. They provide access to frequency domain statistics, range graphs (using synthesized time history), process components, and complex process results. The storm duration for extreme statistics (default 3 hours) is specified via the additional data column.

## Key Content

These commands are available for frequency domain dynamic simulations only.

### Frequency domain results
Outputs a table containing frequency domain statistics for the selected result variable. Available for any result variable for which statistics results are available.

The additional data column specifies the storm duration for extreme statistics results, e.g.: `StormDuration=3` (in hours). If omitted, a default of 3 hours is used.

### Frequency domain range graph
Produces a table containing range graph results: arc length, static value, and standard deviation. For random wave analyses, most probable maximum (MPM) is reported. For regular wave analyses, amplitude is reported.

The additional data column specifies the storm duration as above.

### Frequency domain process components
A table of the harmonic components of the frequency domain solution -- the same components reported by the frequency domain statistics results. No period, object data, or additional data are required.

### Frequency domain process results
A table of the real and imaginary parts of the complex components of the selected result variable.

## Cross-References
- [[Post-processing,OrcaFlexspreadsheet.md|OrcaFlex spreadsheet]]
- [[Post-processing,Instructionformat.md|Instruction format]] -- additional data column usage
- [[Post-processing,Rangegraphcommands.md|Range graph commands]]
- [[Results,Statistics.md|Frequency domain statistics]] -- statistics results reference
- [[Results,Rangegraphs.md|Range graphs]] -- range graph results reference
