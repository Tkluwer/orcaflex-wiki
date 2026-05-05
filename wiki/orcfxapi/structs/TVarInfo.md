---
title: "TVarInfo"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TVarInfo.htm"
source_hash: "04b7e2c76cba2592b65134158b44f61be3756ee7.html"
topics: [struct, variable, enumeration, results]
related_functions: ["C_EnumerateVars2", "EnumerateVarsProc"]
---
# TVarInfo

## Purpose
The `TVarInfo` data structure stores information about a results variable. It is used in the callback procedure `EnumerateVarsProc` which is invoked by a call to `C_EnumerateVars2`.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | The size in bytes of the structure being passed to `EnumerateVarsProc`. Do not access members whose offset is greater than or equal to Size. |
| VarID | int | The ID of the results variable. This is the value passed to `C_GetTimeHistory2`, `C_GetRangeGraph4`, `C_OpenLinkedStatistics2` etc. Can also be obtained via `C_GetVarID`. |
| lpVarName | LPCTSTR | The name of the results variable. |
| lpVarUnits | LPCTSTR | The units of the results variable. |
| lpFullName | LPCTSTR | The full name of the results variable (including units) as it would appear on an OrcaFlex graph. |
| ObjectHandle | TOrcFxAPIHandle | The handle to the object which was passed to `C_EnumerateVars2`. |

## Remarks
The memory referred to by the string pointers (`lpVarName`, `lpVarUnits`, `lpFullName`) is only available for the duration of the call to `EnumerateVarsProc`. If you wish to record these strings then you must take copies.

## Unicode and ANSI
The Unicode structure name is `TVarInfoW` and the ANSI structure name is `TVarInfoA`.

## Used By
- [[EnumerateVarsProc]]
- [[C_EnumerateVars2]]
