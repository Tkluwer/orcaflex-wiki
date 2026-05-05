---
title: "Automation: Introduction"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Automation,Introduction.htm"
toc_path: "Automation"
source_hash: "76f85e4486cd4a7822298d189e91fd06e78160cc.html"
topics: [automation, post-processing, batch-processing, OrcFxAPI, programming-interface]
entities_referenced: [OrcaFlex spreadsheet, OrcFxAPI, MATLAB interface, Python interface]
concepts_referenced: [automation, post-processing, batch-processing, text-data-files, batch-script, post-calculation-actions, real-time-monitoring]
related_pages: ["Post-processing,OrcaFlexspreadsheet.md", "Post-processing,Introduction.md", "Automation,Batchprocessing.md", "Textdatafiles,Automatinggeneration.md", "Batchscript,Automatingscriptgeneration.md", "Generaldata,Postcalculationactions.md"]
last_ingested: "2026-05-05"
---
# Automation: Introduction

## Summary
This page introduces the three main automation and post-processing facilities provided by OrcaFlex: the OrcaFlex Excel spreadsheet for automated results extraction and custom post-processing, the batch processing facility for unattended simulation runs, and the OrcFxAPI programming interface (DLL) for programmatic control via MATLAB, Python, or other languages. These tools collectively enable efficient, automated workflows that scale from simple post-processing to complex programmatic integrations.

## Key Content

### Facility 1: OrcaFlex Spreadsheet
OrcaFlex is supplied with a special Excel spreadsheet that automates the extraction of simulation results into Excel. Users can then use normal Excel calculation facilities for customized post-processing and graphing.

### Facility 2: Batch Processing
The batch processing facility enables running a set of simulations in unattended mode (e.g., overnight). Simulations can be of pre-prepared data files or specified by a batch script file that defines variations on a base data file. The OrcaFlex spreadsheet also has facilities for automating production of text data files and batch script files, though batch scripts are now considered a legacy method. Models can define post calculation actions which are executed after batch analyses.

### Facility 3: OrcFxAPI (Programming Interface)
OrcaFlex includes a well-documented programming interface called OrcFxAPI (OrcaFlex Application Program Interface). It is a Windows DLL installed with OrcaFlex that provides facilities for:
- Programmatically setting data
- Calculating static positions
- Extracting results from calculations or pre-run simulation files

The easiest way to drive OrcaFlex through OrcFxAPI is using the interfaces to MATLAB and Python scripting -- both included in the OrcaFlex installation.

Other applications of OrcFxAPI include:
- Real-time monitoring of pipes, moorings, etc.
- Linking to other modelling software
- Writing programs to automate post-processing
- Using OrcaFlex as a statics calculation engine

For further information or to discuss possible applications, users should contact Orcina.

## Cross-References
- [[Post-processing,OrcaFlexspreadsheet.md|OrcaFlex spreadsheet]] -- the special Excel spreadsheet for post-processing
- [[Post-processing,Introduction.md|Post-processing: Introduction]] -- post-processing automation
- [[Automation,Batchprocessing.md|Batch processing]] -- unattended simulation runs
- [[Textdatafiles,Automatinggeneration.md|Automating text data file generation]] -- generating text data files from spreadsheet
- [[Batchscript,Automatingscriptgeneration.md|Automating script generation]] -- legacy batch script generation
- [[Generaldata,Postcalculationactions.md|Post calculation actions]] -- actions executed after batch analyses
- OrcFxAPI documentation (external): https://www.orcina.com/webhelp/OrcFxAPI/
- MATLAB interface (external): https://www.orcina.com/webhelp/OrcFxAPI/Redirector.htm?MATLABinterface,Introduction.htm
- Python interface (external): https://www.orcina.com/webhelp/OrcFxAPI/Redirector.htm?Pythoninterface,Introduction.htm
