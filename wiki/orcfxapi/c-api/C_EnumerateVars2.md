---
title: "C_EnumerateVars2"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_EnumerateVars2(TOrcFxAPIHandle ObjectHandle, const TObjectExtra2 *lpObjectExtra, int ResultType, TEnumerateVarsProc EnumerateVarsProc, int *lpNumberOfVars, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_EnumerateVars2.htm"
source_hash: "dc4163b85ac25dea8ac199c7e938ca129c218888.html"
topics: ["results", "enumeration", "variables"]
related_functions: ["EnumerateVarsProc.md"]
---
# C_EnumerateVars2

## Signature
```c
void C_EnumerateVars2(
    TOrcFxAPIHandle ObjectHandle,
    const TObjectExtra2 *lpObjectExtra,
    int ResultType,
    TEnumerateVarsProc EnumerateVarsProc,
    int *lpNumberOfVars,
    int *lpStatus
);
```

## Description
`C_EnumerateVars2` is called to obtain a list of all available results variables. You specify the object and the type of result (time history, range graph or linked statistics). Then the callback function `EnumerateVarsProc` is called once for each available results variable and passed details of that results variable. If you just wish to find out how many available results variables there are then pass `NULL` for the `EnumerateVarsProc` parameter.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object for which you want available results variable information. |
| lpObjectExtra | const TObjectExtra2* | IN | Points to a `TObjectExtra2` variable which specifies additional information, e.g. where on the object results are required. Can be `NULL` if no additional information is needed. This information is only needed if both: (1) the object is the environment or a line, or if you want results for a wing attached to a 6D buoy, or if you want position results for a winch; and (2) `ResultType` is `rtTimeHistory`, `rtLinkedStatistics` or `rtFrequencyDomain`. Otherwise pass `NULL`. |
| ResultType | int | IN | One of `rtTimeHistory`, `rtRangeGraph`, `rtLinkedStatistics` or `rtFrequencyDomain`. These constants are defined in the C++ header file `OrcFxAPI.h`. |
| EnumerateVarsProc | TEnumerateVarsProc | IN | A callback function to handle enumeration of the results variables. This callback function is called once for each available results variable. You can pass `NULL` for this parameter if you only want to find out how many available results variables there are. |
| lpNumberOfVars | int* | OUT | Points to a variable in which the number of available results variables is returned. The callback function `EnumerateVarsProc` will be called this many times -- once for each available results variable. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## Notes
The Unicode function name is `C_EnumerateVars2W` and the ANSI function name is `C_EnumerateVars2A`.

## See Also
- [[../structs/TObjectExtra2.md]] -- additional object specification structure
- [[../structs/TVarInfo.md]] -- variable information structure
- [[EnumerateVarsProc.md]] -- callback function type for enumeration
