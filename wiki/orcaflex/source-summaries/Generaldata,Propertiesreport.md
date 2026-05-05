---
title: "General data: Properties report"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Generaldata,Propertiesreport.htm"
toc_path: "Modelling, data and results|General data"
source_hash: "19e76115aad94191d3e72ace16eb7bd4aac9e798.html"
topics: [properties-report, simulation-duration, log-samples, file-size, restart-state, CPU-time, wall-clock-time, log-files]
entities_referenced: []
concepts_referenced: [properties-report, simulation-duration, log-sample-interval, simulation-file-size, log-files, restart-state, CPU-time, wall-clock-time, vortex-tracking]
related_pages: ["Generaldata,Analysis.md", "Generaldata,Logging.md", "Generaldata,Explicitintegration.md", "Generaldata,Restartstate.md", "Generaldata,Results.md"]
last_ingested: "2026-05-05"
---
# General data: Properties report

## Summary
This page describes the general data properties report, available from the popup menu on the data form. It reports simulation duration, log sample details (target and actual interval, start time, number of samples, sample frequency, samples per wave cycle), estimated simulation file size, log file locations, simulation timing (CPU time and wall clock time), and restart recording times (target and actual). This report is primarily informational and diagnostic.

## Key Content

The general data properties report is available from the popup menu on the data form. It reports the following:

### Simulation duration
The total duration of the simulation, i.e. the sum of all the stage durations.

### Target log sample interval, actual log sample interval
Target log sample interval is the value given on the data form. Actual sample interval is that achieved by OrcaFlex, and is the nearest whole multiple of the inner time step to the target sample interval.

### Log start time
The simulation time at which logging begins.

### Total number of log samples
The total number of log samples over the whole simulation, i.e. simulation duration / actual log sample interval.

### Number of log samples recorded
The actual number of log samples recorded by OrcaFlex, from the log start time to the end of the simulation. Only reported if the log start time differs from the simulation start time.

### Log sample frequency
Calculated as 1 / actual log sample interval.

### Log samples per wave cycle
This is only available for a single regular wave train, in which case the value is wave period / actual log sample interval.

### Estimated simulation file size
An estimate of the file size when the completed simulation is saved. This may be inaccurate for models using vortex tracking and which log vortices, because the number of vortices is variable and depends upon the evolution of the simulation.

### Log file location(s)
This reports the location of any log files used by an OrcaFlex simulation. Small log files are stored in memory to improve performance and larger files are stored in the Windows Temp folder.

### Simulation CPU time, simulation wall clock time
The time taken to perform the simulation. The CPU time is the sum of CPU times over all CPUs used and the wall clock time is the real time that elapsed whilst simulating -- the time which would have been indicated to have elapsed by a clock on the wall. These values can also be obtained using the API.

### Target restart recording times, actual restart recording times
The times at which restart state is recorded. The actual values may differ from the target values, because restart state is recorded at log sample times. If a target restart recording time does not land exactly on a log sample time, then the restart state will be recorded at the nearest log sample time.

## Cross-References
- [[Generaldata,Analysis.md|General data: Analysis]] (stage durations)
- [[Generaldata,Logging.md|General data: Logging]] (log sample interval, log start time, log files)
- [[Generaldata,Explicitintegration.md|General data: Explicit Integration]] (inner time step)
- [[Generaldata,Restartstate.md|General data: Restart State]] (restart recording times)
- [[Generaldata,Results.md|General data: Results]] (wall clock time, CPU time, log file location via API)
- Vortex tracking models (VIV max number of vortices logged)
- Wave data (regular wave train)
