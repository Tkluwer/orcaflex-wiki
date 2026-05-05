---
title: "Simulation files"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Simulationfiles.htm"
toc_path: "User interface|OrcaFlex files"
source_hash: "265dca863ef70c0476cbaf2b83a5742854191d1e.html"
topics: [files, simulation files, .sim, results, binary, log, restart state, model data]
entities_referenced: []
concepts_referenced: [simulation files, binary data file, model state, restart state, log file, simulation generation, post-processing]
related_pages: ["Datafiles.md", "Logfiles.md"]
last_ingested: "2026-05-05"
---
# Simulation files

## Summary
This page describes OrcaFlex simulation files (`.sim`), which are binary files storing model data, the latest calculated state, optional restart state, and dynamic simulation log results. It lists the four ways simulation files can be generated and the four ways results can be post-processed from them.

## Key Content

### Structure
Results from OrcaFlex calculations (statics or dynamics) are saved to simulation files (`.sim`). These are binary files containing the following sections:

1. **The model data** -- essentially a binary data file.
2. **The latest calculated state** (positions, loads etc.) of the model. This section allows static state results to be retrieved and also enables partially-run dynamic simulations to be continued.
3. **Optional restart state** to facilitate mid-simulation restarts.
4. **The log file** which contains results for a dynamic simulation. This section is not present for static state simulation files.

### Generation Methods
Simulation files can be generated in these ways:

1. Interactively from the main OrcaFlex window using File | Save or File | Save as after a calculation.
2. From the batch processing form.
3. From Distributed OrcaFlex.
4. From the OrcaFlex programming interface (OrcFxAPI).

### Post-Processing Methods
Results can be post-processed from simulation files in these ways:

1. Interactively from the results form.
2. From the OrcaFlex spreadsheet.
3. From the OrcaFlex programming interface.
4. Using post calculation actions.

## Cross-References
- [[Datafiles.md|Data files]] -- binary data file format
- [[Logfiles.md|Log files]] -- log file storage
- Filemenu.htm -- File | Save, File | Save as
- Automation,Batchprocessing.htm -- batch processing
- DistributedOrcaFlex.htm -- Distributed OrcaFlex
- Automation,Introduction.htm -- OrcFxAPI
- Results,Producingresults.htm -- results form
- Post-processing,OrcaFlexspreadsheet.htm -- OrcaFlex spreadsheet
- Generaldata,Postcalculationactions.htm -- post calculation actions
- Generaldata,Restartstate.htm -- restart state
- Restartanalyses.htm -- restart analyses
