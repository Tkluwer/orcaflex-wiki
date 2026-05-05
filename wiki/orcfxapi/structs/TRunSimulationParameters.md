---
title: "TRunSimulationParameters"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TRunSimulationParameters.htm"
source_hash: "12c5fa1994558229e1932c5f207c48168205c0d0.html"
topics: [struct, simulation, auto-save, parameters]
related_functions: ["C_ProcessBatchScript", "C_RunSimulation2"]
---
# TRunSimulationParameters

## Purpose
The `TRunSimulationParameters` data structure specifies optional extra parameters for the `C_RunSimulation2` function, including auto-save functionality.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set to `sizeof(TRunSimulationParameters)` before calling a function with a `TRunSimulationParameters` parameter. |
| EnableAutoSave | BOOL | If zero, simulation auto save is disabled. If non-zero, simulation auto save is enabled. When enabled, simulations are saved periodically during `C_RunSimulation2`: at intervals specified by `AutoSaveIntervalMinutes`, and once when the simulation completes successfully. |
| AutoSaveIntervalMinutes | int | Only used if auto save is enabled. The interval in minutes between auto saves. |
| AutoSaveFileName | LPCTSTR | Only used if auto save is enabled. The file name to be used for auto saves. |

## Unicode and ANSI
The Unicode structure name is `TRunSimulationParametersW` and the ANSI structure name is `TRunSimulationParametersA`.

## Used By
- [[C_ProcessBatchScript]]
- [[C_RunSimulation2]]
