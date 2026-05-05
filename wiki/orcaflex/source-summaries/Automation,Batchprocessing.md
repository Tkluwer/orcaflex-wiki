---
title: "Automation: Batch processing"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Automation,Batchprocessing.htm"
toc_path: "Automation"
source_hash: "d991139898f7db96e4faa3f8ee07521fb252352b.html"
topics: [automation, batch-processing, multithreading, unattended-mode, parallel-execution]
entities_referenced: [Batch script, Data files, Simulation files, Fatigue analysis, OrcaFlex spreadsheet, Python scripts, Batch command scripts]
concepts_referenced: [batch-processing, multithreading, auto-save, job-ordering, save-threads, post-calculation-actions]
related_pages: ["Batchscript,Introduction.md", "Post-processing,OrcaFlexspreadsheet.md", "Fatigueanalysis,Introduction.md", "Generaldata,Postcalculationactions.md"]
last_ingested: "2026-05-05"
---
# Automation: Batch processing

## Summary
Batch processing in OrcaFlex allows simulations, script files, post-processing spreadsheets, and fatigue analyses to be run in unattended mode via the Calculation | Batch processing menu item. It supports nine types of jobs including data files, simulation files, batch scripts, fatigue analyses, spreadsheets, Python scripts, batch command scripts, and list files. The system leverages multi-core processors with a specific task execution order and configurable save threads for optimal performance.

## Key Content

### Supported Job Types
Batch processing supports the following job types, which can be mixed in any number:

1. **Static analysis** of OrcaFlex data files (`.dat` or `.yml`): performs statics and saves to a `.sim` simulation file.
2. **Dynamic analysis** of OrcaFlex data files (`.dat` or `.yml`): performs statics, runs dynamic simulation, saves to `.sim` file.
3. **Partially-run simulation files** (`.sim`): finishes the dynamic simulation and overwrites the original file.
4. **Batch script files** (`.txt`): text files containing OrcaFlex script commands for systematic variations on a base data file.
5. **Fatigue analysis files** (`.ftg` or `.yml`): performs fatigue analysis, saves results to binary `.ftg` file and results tables to `.xlsx`.
6. **OrcaFlex spreadsheets** (`.xls` or `.xlsx`): processes all post-processing sheets. If "contains dependencies" is checked, the workbook is processed as a single job using a single thread. Otherwise, each instructions sheet is broken into multiple load cases processed simultaneously.
7. **Python scripts** (`.py`): processed by an external Python process.
8. **Batch command scripts** (`.bat` or `.cmd`): processed by the system command interpreter (`cmd.exe`).
9. **Text list files** (`.lst`): contains one file name per line; relative paths are relative to the `.lst` file's directory.

**Note:** If you wish to use Excel while OrcaFlex processes spreadsheets in a batch, open Excel directly and then open your file. Do NOT double-click on an Excel file while OrcaFlex is processing spreadsheets -- this causes Windows to try to use the copy of Excel already in use by OrcaFlex, resulting in unpredictable failures.

### Auto-save
OrcaFlex can auto-save partially-completed dynamic simulations at regular intervals during batch jobs. This is useful for computers prone to overnight power failures -- the part-run simulation file can be loaded and continued rather than re-running from scratch.

### Multithreading

Batch processing uses multiple processor cores. Tasks are processed in a specific order due to dependencies:

1. **Batch script files** are processed first (they often output data files).
2. **Data and simulation files** are processed next.
3. **Fatigue files** are processed next (they use simulation files as input).
4. **OrcaFlex spreadsheet files** or load cases are processed next.
5. **Python or batch command scripts** are processed last (typically to collate output from other jobs).

Commands in batch script files are processed sequentially in job list order. Simulations initiated with `RunDynamics` cannot be performed in parallel. Using `SaveData` instead of `RunDynamics` when creating batch scripts is recommended so that data files can be processed in parallel by all available cores.

Python or batch command scripts are also executed sequentially.

### Save Thread Configuration
OrcaFlex creates a single dedicated thread for saving simulation files. With high thread counts and large simulation files this may not be sufficient. Additional save threads can be specified in the registry:

- Key: `HKEY_LOCAL_MACHINE\SOFTWARE\Wow6432Node\Orcina\OrcaFlex`
- Name: `Batch Save Thread Count Preference`
- Type: `REG_DWORD`
- Data: A value between 1 and the core count

Limiting save threads avoids flooding the disk or network. For most situations a single save thread is sufficient.

### Batch Form User Interface

**Add files**: Launches a file browser with an "include restart parents" option. Files can also be added by drag and drop, even while a batch is running.

**Remove files**: Removes highlighted files from the jobs list.

**Check files**: Opens each file, checks for valid data or script commands, reports errors. For spreadsheets and fatigue files, only confirms file existence.

**Run batch**: Processes all jobs. Failed jobs are abandoned but others still run. All errors reported after completion.

**Pause batch**: Pauses running jobs, freeing processor resources for other processes.

**Stop batch**: Terminates processing.

**Show warnings**: Displays all warnings generated during calculations. Warnings are suppressed in batch mode; this button allows post-simulation review.

**Skip dynamics**: If checked, dynamics are not performed for data files even if dynamics is enabled for the model.

**Close program when batch completes**: If checked, OrcaFlex closes after jobs complete. Intended for networked licence users to release licence claims promptly.

## Cross-References
- [[Batchscript,Introduction.md|Batch script: Introduction]] -- script files commonly used in batch processing
- [[Post-processing,OrcaFlexspreadsheet.md|OrcaFlex spreadsheet]] -- spreadsheet processing in batch
- [[Fatigueanalysis,Introduction.md|Fatigue analysis]] -- fatigue files in batch jobs
- [[Generaldata,Postcalculationactions.md|Post calculation actions]] -- actions executed after batch analyses
- [[Datafiles.md|Data files]] -- `.dat` and `.yml` file formats
- [[Simulationfiles.md|Simulation files]] -- `.sim` file format
- [[Restartanalyses.md|Restart analyses]] -- restart parent models
- [[Variationmodels.md|Variation models]] -- parent models for restart analyses
- [[DistributedOrcaFlex.md|Distributed OrcaFlex]]
- [[Batchscript,Scriptcommands.md|Script commands]] -- RunDynamics, SaveData commands
- [[Relativepaths.md|Relative paths]]
- [[Preferences.md|Preferences]] -- auto-save settings
