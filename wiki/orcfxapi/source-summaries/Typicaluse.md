---
title: "Typical use"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Typicaluse.htm"
toc_path: "Introduction"
source_hash: "9748d8c13c32f43f000c656c368d48d4dd71063c.html"
topics: ["api-usage", "post-processing", "real-time-monitoring", "workflow"]
entities_referenced: ["C_CreateModel", "C_LoadSimulation", "C_EnumerateObjects", "C_GetSampleTimes", "C_GetTimeHistory2", "C_GetRangeGraph4", "C_OpenLinkedStatistics2", "C_DestroyModel", "C_LoadData", "C_SetDataDouble", "C_SetDataInteger", "C_SetDataString", "C_CalculateStatics", "C_GetVarID", "C_SolveEquation"]
concepts_referenced: ["post-processing", "real-time-monitoring", "statics-calculation", "time-history-extraction"]
related_pages: []
last_ingested: "2026-05-05"
---
# Typical use

## Summary
This page describes the two primary use cases that motivated the development of OrcFxAPI: post-processing results of simulations and real-time monitoring. It outlines the typical sequence of API function calls for each scenario, providing a high-level workflow overview. The post-processing use case focuses on extracting results from pre-run simulations, while the real-time monitoring use case leverages the OrcaFlex statics calculation to estimate line configurations from limited sensor data.

## Key Content

The development of OrcFxAPI has been motivated by two different applications: post-processing results of simulations, and real-time monitoring. The selection of functions available reflects these two motivations. However, this does not mean that these are the only possible uses -- feel free to use your imagination to devise different applications. Should you find that OrcFxAPI does not provide the function that you need then please contact Orcina.

### Post-processing results of simulations

This was the original motivation for the development of OrcFxAPI. The idea is to automate the processing of results from pre-run OrcaFlex simulations. The normal sequence of calls for this mode of use is:

1. `C_CreateModel` to create a model into which to load and examine simulations.
2. `C_LoadSimulation` to load a simulation file into the model.
3. `C_EnumerateObjects` to build a list of objects in the model.
4. `C_GetSampleTimes` to get the time values that apply to the time histories.
5. `C_GetTimeHistory2` called repeatedly, once for each variable for which you want to extract time history results.
6. If you wish to extract results from other simulations then `C_LoadSimulation` can be called again and the above process repeated. Note that it is not necessary to create a second model for a second simulation file -- you can simply re-use the original model you created.
7. Other types of results can be extracted using `C_GetRangeGraph4` or `C_OpenLinkedStatistics2`.
8. `C_DestroyModel` to destroy the model and free all the memory used by it.

### Real-time monitoring

More recently OrcFxAPI has been used for real-time monitoring on offshore vessels. The typical application is in monitoring a line -- i.e. a pipe, mooring or cable -- that hangs between the vessel and the seabed. Real time sensors are used to monitor some values, e.g. the positions of the top and bottom ends of the line. The OrcaFlex statics calculation is then used to calculate the configuration of the whole line from this limited real time sensor data. This enables a wide range of results -- e.g. line shape, tension, bend moment, stress, etc. -- to be estimated from the limited real time sensor data. Note that because this uses a static analysis it is not suitable if inertial effects are significant.

A typical sequence of calls is:

1. `C_CreateModel` to create an OrcaFlex model.
2. `C_LoadData` to load a previously prepared OrcaFlex data file. This file should contain the base data for the system being analysed.
3. `C_SetDataDouble`, `C_SetDataInteger`, `C_SetDataString` to apply the readings from the real-time monitoring to the OrcaFlex model.
4. `C_CalculateStatics` to perform the OrcaFlex statics calculation.
5. `C_GetVarID`, `C_GetRangeGraph4` to extract results for the line.
6. `C_DestroyModel` to destroy the model and free all the memory used by it.

Note that in some applications you may need to call `C_CalculateStatics` repeatedly. For example you may not be able to monitor the bottom end position but you are instead monitoring some other variable, say the line position 10m below the top. In this situation you could give OrcaFlex an estimated bottom end position and then call `C_CalculateStatics` repeatedly, adjusting the estimated bottom end position until the OrcaFlex static solution matches the observed position of the pipe at the 10m point. The `C_SolveEquation` function is provided to help in such cases.

## Cross-References

- C_CreateModel -- referenced but page not yet ingested
- C_LoadSimulation -- referenced but page not yet ingested
- C_EnumerateObjects -- referenced but page not yet ingested
- C_GetSampleTimes -- referenced but page not yet ingested
- C_GetTimeHistory2 -- referenced but page not yet ingested
- C_GetRangeGraph4 -- referenced but page not yet ingested
- C_OpenLinkedStatistics2 -- referenced but page not yet ingested
- C_DestroyModel -- referenced but page not yet ingested
- C_LoadData -- referenced but page not yet ingested
- C_SetDataDouble -- referenced but page not yet ingested
- C_SetDataInteger -- referenced but page not yet ingested
- C_SetDataString -- referenced but page not yet ingested
- C_CalculateStatics -- referenced but page not yet ingested
- C_GetVarID -- referenced but page not yet ingested
- C_SolveEquation -- referenced but page not yet ingested
