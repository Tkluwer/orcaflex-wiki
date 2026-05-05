---
title: "TTimeHistorySpecification"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TTimeHistorySpecification.htm"
source_hash: "8bb1f6ad7ea62f30f70a08debcf6865b5418bb3e.html"
topics: [struct, time-history, results, multi-variable]
related_functions: ["C_GetMultipleTimeHistories", "C_GetTimeHistory2"]
---
# TTimeHistorySpecification

## Purpose
The `TTimeHistorySpecification` data structure is used to define individual time history variables when calling `C_GetMultipleTimeHistories`. With the exception of the period, which is passed separately, this structure contains the input arguments to `C_GetTimeHistory2`.

## Members
| Name | Type | Description |
|------|------|-------------|
| ObjectHandle | TOrcFxAPIHandle | The handle of the object for which results are to be obtained. |
| lpObjectExtra | TObjectExtra2* | Points to a `TObjectExtra2` variable which specifies additional information, e.g. where on the object results are required. Can be `NULL` if no additional information is needed. |
| VarID | int | Specifies the OrcaFlex variable for which the time history results are requested. Call `C_GetVarID` to obtain a `VarID` from a variable name. |

## Unicode and ANSI
The Unicode structure name is `TTimeHistorySpecificationW` and the ANSI structure name is `TTimeHistorySpecificationA`.

## Used By
- [[C_GetMultipleTimeHistories]]
