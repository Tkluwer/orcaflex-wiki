---
title: "C_EnumerateVars"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_EnumerateVars(TOrcFxAPIHandle ObjectHandle, const TObjectExtra *lpObjectExtra, int ResultType, TEnumerateVarsProc EnumerateVarsProc, int *lpNumberOfVars, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_EnumerateVars.htm"
source_hash: "b9cf47d0203b17d6cc07f5c42d5744d02ee94b9f.html"
topics: ["results", "enumeration", "variables", "deprecated"]
related_functions: ["C_EnumerateVars2.md", "EnumerateVarsProc.md"]
---
# C_EnumerateVars

## Signature
```c
void C_EnumerateVars(
    TOrcFxAPIHandle ObjectHandle,
    const TObjectExtra *lpObjectExtra,
    int ResultType,
    TEnumerateVarsProc EnumerateVarsProc,
    int *lpNumberOfVars,
    int *lpStatus
);
```

## Description
`C_EnumerateVars` has been superseded by `C_EnumerateVars2`. We recommend that any new code you write uses `C_EnumerateVars2`.

`C_EnumerateVars` is called to obtain a list of all available results variables. You specify the object and the type of result (time history, range graph or linked statistics). Then the callback function `EnumerateVarsProc` is called once for each available results variable and passed details of that results variable. If you just wish to find out how many available results variables there are then pass `NULL` for the `EnumerateVarsProc` parameter.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | See the `ObjectHandle` parameter of `C_EnumerateVars2`. |
| lpObjectExtra | const TObjectExtra* | IN | Points to a `TObjectExtra` variable which specifies additional information, e.g. where on the object results are required. Can be `NULL` if no additional information is needed. This information is only needed if both: (1) the object is the environment or a line, and (2) `ResultType` is `rtTimeHistory`, `rtLinkedStatistics` or `rtFrequencyDomain`. Otherwise pass `NULL`. |
| ResultType | int | IN | See the `ResultType` parameter of `C_EnumerateVars2`. |
| EnumerateVarsProc | TEnumerateVarsProc | IN | See the `EnumerateVarsProc` parameter of `C_EnumerateVars2`. |
| lpNumberOfVars | int* | OUT | See the `lpNumberOfVars` parameter of `C_EnumerateVars2`. |
| lpStatus | int* | OUT | See the `lpStatus` parameter of `C_EnumerateVars2`. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## Notes
The Unicode function name is `C_EnumerateVarsW` and the ANSI function name is `C_EnumerateVarsA`.

## See Also
- [[../structs/TObjectExtra.md]] -- additional object specification structure
- [[../structs/TVarInfo.md]] -- variable information structure
- [[C_EnumerateVars2.md]] -- preferred function for enumerating variables
- [[EnumerateVarsProc.md]] -- callback function type for enumeration
