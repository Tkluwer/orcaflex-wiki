---
title: "TExtFnResultInfo"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TExtFnResultInfo.htm"
source_hash: "394e1dd25b122f868d88e863e6ea7ad1e8f739cb.html"
topics: ["struct", "external-function", "result"]
related_functions: ["../c-api/C_RegisterExternalFunctionResult.md"]
---
# TExtFnResultInfo

## Purpose
The `TExtFnResultInfo` defines an external function result.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set this member to `sizeof(TExtFnResultInfo)` before calling a function with a `TExtFnResultInfo` parameter. |
| ID | int | The ID of the result. This ID is passed in the `ResultID` field of the `TExtFnInfo` structure on `eaLogResultCreate`, `eaLogResultDestroy` and `eaDeriveResults` actions. |
| lpName | LPCWSTR | A pointer to a string containing the result name. |
| lpUnits | LPCWSTR | A pointer to a string containing the result units. The string should be one of the predefined units string codes that OrcaFlex recognises. |

## Used By
- [[../c-api/C_RegisterExternalFunctionResult.md|C_RegisterExternalFunctionResult]]
- [[TExtFnInfo.md|TExtFnInfo]]

## Notes
- Unicode and ANSI: The Unicode structure name is `TExtFnResultInfoW` and the ANSI structure name is `TExtFnResultInfoA`.
- If the units string is `"deg"` then range jump suppression will be performed for the result.
- Units string codes and their SI/US equivalents are documented for the equivalent Python `ExternalFunctionInfo` structure.
