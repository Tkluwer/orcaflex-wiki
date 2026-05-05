---
title: "TUseCalculatedPositionsForStaticsParameters"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TUseCalculatedPositionsForStaticsParameters.htm"
source_hash: "2738c1841869c86f31203e2e2aafb0939d5661fa.html"
topics: [struct, statics, positions, calculated]
related_functions: ["C_GetDefaultUseCalculatedPositionsForStaticsParameters", "C_UseCalculatedPositionsForStatics"]
---
# TUseCalculatedPositionsForStaticsParameters

## Purpose
The `TUseCalculatedPositionsForStaticsParameters` structure is used to control the functionality of the `C_UseCalculatedPositionsForStatics` function.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set to `sizeof(TUseCalculatedPositionsForStaticsParameters)` before calling a function with a `TUseCalculatedPositionsForStaticsParameters` parameter. |
| SetLinesToUserSpecifiedStartingShape | BOOL | If `TRUE`, calling `C_UseCalculatedPositionsForStatics` is equivalent to the Model | Use specified starting shape for lines menu item. If `FALSE`, it is equivalent to the Model | Use calculated positions menu item. |
| SimulationTime | double | If set to `OrcinaDefaultReal()`, calculated positions will be based on the static state (if the model is in statics completed state) or the latest calculated simulation time. Otherwise, positions will be based on the closest log sample to the specified simulation time. |

## Used By
- [[C_GetDefaultUseCalculatedPositionsForStaticsParameters]]
- [[C_UseCalculatedPositionsForStatics]]
