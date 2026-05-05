---
title: "TNewModelParams"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TNewModelParams.htm"
source_hash: "f4b4ceea03e754aac270456b4b279e1394ef5141.html"
topics: [struct, model-creation]
related_functions: ["C_NewModel"]
---
# TNewModelParams

## Purpose
The `TNewModelParams` data structure is passed to `C_NewModel` to specify the model type and parent model.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set this member to `sizeof(TNewModelParams)` before calling a function with a `TNewModelParams` parameter. |
| ModelType | int | Determines the type of model: standard, variation model or restart analysis. One of `mtStandard` (1), `mtVariation` (2), or `mtRestart` (3), defined in `OrcFxAPI.h`. |
| ParentFileName | LPCSTR | For `mtStandard` this field is ignored. For `mtVariation` and `mtRestart` this is the file name of the parent model. |

## Unicode and ANSI
The Unicode structure name is `TNewModelParamsW` and the ANSI structure name is `TNewModelParamsA`.

## Used By
- [[C_NewModel]]
