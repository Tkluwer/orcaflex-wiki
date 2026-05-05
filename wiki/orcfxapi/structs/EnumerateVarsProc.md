---
title: "EnumerateVarsProc"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/EnumerateVarsProc.htm"
source_hash: "9586259171ceb1eacfae47143436e8e59b689e99.html"
topics: [callback, enumeration, variables, results]
---
# EnumerateVarsProc

## Signature
```c
void __stdcall EnumerateVarsProc(
    const TVarInfo *lpVarInfo
);
```

## Purpose
Application-defined callback function that processes results variable information from the `C_EnumerateVars2` function. After `C_EnumerateVars2` has been called, `EnumerateVarsProc` is called once for each available results variable.

## Parameters
| Name | Direction | Description |
|------|-----------|-------------|
| lpVarInfo | IN | Points to a `TVarInfo` structure which contains information about the results variable (VarID, name, units, full name, and object handle). |

## Notes
- Called once per available results variable.
- The string pointers in `TVarInfo` (`lpVarName`, `lpVarUnits`, `lpFullName`) are only valid for the duration of the callback. Copy these strings if you need to retain them.
- The `VarID` from `lpVarInfo` can be used directly with `C_GetTimeHistory2`, `C_GetRangeGraph4`, `C_OpenLinkedStatistics2`, etc.

## See Also
- [[C_EnumerateVars2]]
- [[TVarInfo]]
