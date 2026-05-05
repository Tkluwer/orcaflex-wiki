---
title: "General data: Results"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Generaldata,Results.htm"
toc_path: "Modelling, data and results|General data"
source_hash: "f9403b5d70e3bc67910e166fb34cc323ffe7b49a.html"
topics: [results, spectral-density, time-history-synthesis, wave-drift-load, wall-clock-time, CPU-time, log-files, implicit-solver, iteration-count, time-step, general-data-results]
entities_referenced: [General]
concepts_referenced: [spectral-density, fundamental-frequency, time-history-synthesis, wave-drift-load, wall-clock-time, CPU-time, implicit-solver-iteration-count, implicit-solver-time-step, ramp-factor, simulation-time, OrcFxAPI]
related_pages: ["Generaldata,Dynamics.md", "Generaldata,Implicitintegration.md", "Generaldata,Frequencydomain.md", "Generaldata,Propertiesreport.md", "Generaldata,Logging.md"]
last_ingested: "2026-05-05"
---
# General data: Results

## Summary
This page covers the results available from the general data object. It documents the settings that control results output (spectral density fundamental frequency, sample interval for time history synthesis, wave drift load component seed) and the output values themselves (wall clock time, CPU time, log file locations, simulation time, ramp factor, implicit solver iteration count, implicit solver time step). Code examples are provided for extracting timing results via the spreadsheet, Python, MATLAB, and C interfaces.

## Key Content

### Spectral density fundamental frequency
Only available for time domain analyses. Defines the fundamental (minimum) frequency for spectral density graphs derived from time histories. The default value is usually quite reasonable, but smaller values may sometimes be required to achieve good resolution of the spectral form.

### Sample interval for time history synthesis
Only available for frequency domain analyses. Defines the sample interval for time histories synthesised from frequency domain processes.

### Wave drift load component seed
Only available for frequency domain analyses at low frequency solution frequencies. Defines the seed used in a random number generator to assign phases when synthesising replays and time histories from frequency domain processes associated with the wave drift load process.

### Wall clock time, CPU time
These two output values, found on the properties report, can also be obtained through the OrcaFlex automation interface. Both report the time taken to perform the dynamic simulation.

| Measure | Description |
|---------|-------------|
| **Wall clock time** | Measures the real time, in seconds, that elapsed between the start and finish of the simulation. |
| **CPU time** | Measures the total CPU time, in seconds, summed over all processors in the system. |

The results can be extracted using the OrcaFlex post-processing spreadsheet. Use the **Get Data** command with object name **General** and data name **WallClockTime** or **CPUTime**.

From the Python or MATLAB interfaces:
```python
WallClockTime = model.general.WallClockTime
CPUTime = model.general.CPUTime
```

From C or C++ you should call `C_GetDataDouble` passing the handle of the general data object and data name `"WallClockTime"` or `"CPUTime"`.

### Log file location(s)
This value, also found on the properties report, can be obtained with the automation techniques described above using the name **LogFileLocation**. This value is the location of any log files used by an OrcaFlex simulation.

## Results
For general information on selecting and producing results, see the producing results topic.

### Time
The simulation time.

### Ramp
The ramping factor.

### Implicit solver iteration count
The number of iterations used by the implicit integration scheme to solve the dynamic equilibrium equations.

### Implicit solver time step
The time step used by the implicit integration scheme. This is most useful when you are using a variable time step.

## Cross-References
- [[Generaldata,Dynamics.md|General data: Dynamics]] (implicit integration overview)
- [[Generaldata,Implicitintegration.md|General data: Implicit Integration]] (variable time step)
- [[Generaldata,Frequencydomain.md|General data: Frequency Domain]] (solution frequencies)
- [[Generaldata,Propertiesreport.md|General data: Properties Report]]
- [[Generaldata,Logging.md|General data: Logging]]
- Spectral density graphs (Results)
- Time history synthesis (Dynamic analysis)
- Wave drift load process (Vessel theory, frequency domain)
- Producing results
- Ramping factor (Dynamic analysis)
- OrcaFlex spreadsheet (post-processing)
- Python Interface, MATLAB Interface
