---
title: "TCreateModelParams"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TCreateModelParams.htm"
source_hash: "1cf72a1202c726c1c83521f1085f185b42dc3039.html"
topics: ["struct", "model", "threading", "create"]
related_functions: ["../c-api/C_CreateModel2.md", "../c-api/C_SetModelThreadCount.md"]
---
# TCreateModelParams

## Purpose
The `TCreateModelParams` data structure is used to specify how a model is created.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set this member to `sizeof(TCreateModelParams)` before calling a function with a `TCreateModelParams` parameter. |
| ThreadCount | int | Specifies the number of processing threads which OrcFxAPI uses for simulation calculations. This can also be modified by calling `C_SetModelThreadCount`. A value of -1 results in the default thread count being used. |

## Used By
- [[../c-api/C_CreateModel2.md|C_CreateModel2]]
- [[../c-api/C_SetModelThreadCount.md|C_SetModelThreadCount]]

## Notes
- Setting `ThreadCount` to -1 uses the default thread count.
- The thread count can be modified after model creation via `C_SetModelThreadCount`.
