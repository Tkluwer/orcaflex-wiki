---
title: "C_GetStaticResult2"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetStaticResult2(TOrcFxAPIHandle ObjectHandle, const TObjectExtra2 *lpObjectExtra, int VarID, double *lpValue, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetStaticResult2.htm"
source_hash: "c3159b0adceacd744b70a4aff788f7416076ce4d.html"
topics: [c-api, results, statics]
related_functions: ["C_GetStaticResult.md", "C_CalculateStatics.md", "C_GetTimeHistory2.md"]
---
# C_GetStaticResult2

## Signature
```c
void C_GetStaticResult2(
    TOrcFxAPIHandle ObjectHandle,
    const TObjectExtra2 *lpObjectExtra,
    int VarID,
    double *lpValue,
    int *lpStatus
);
```

## Description
Call `C_GetStaticResult2` to extract static results. This is the recommended function, superseding `C_GetStaticResult`. This function must be called after calling [[C_CalculateStatics.md]] and before resetting the model (by loading a new model or changing the data).

Calling this function is equivalent to calling [[C_GetTimeHistory2.md]] with the `PeriodNum` member of `lpPeriod` set to `pnStaticState`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object for which you want static results. |
| lpObjectExtra | const TObjectExtra2* | IN | Points to a `TObjectExtra2` variable which specifies additional information, e.g. where on the object results are required. Can be `NULL` if no additional information is needed. |
| VarID | int | IN | Specifies the OrcaFlex variable for which the time history results are requested. Call [[C_GetVarID.md]] to obtain a `VarID` from a variable name. |
| lpValue | double* | OUT | Points to a variable which receives the result. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The static result is returned via `lpValue`, and status via `lpStatus`. |

## Notes
- The Unicode function name is `C_GetStaticResult2W` and the ANSI function name is `C_GetStaticResult2A`.
- This function supersedes `C_GetStaticResult`.

## See Also
- [[TObjectExtra2.md]] -- structure specifying additional object information
- [[C_CalculateStatics.md]] -- calculates statics
- [[C_GetTimeHistory2.md]] -- extracts a single time history
- [[C_GetStaticResult.md]] -- superseded version
