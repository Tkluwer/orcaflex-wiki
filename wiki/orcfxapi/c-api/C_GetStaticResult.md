---
title: "C_GetStaticResult"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetStaticResult(TOrcFxAPIHandle ObjectHandle, const TObjectExtra *lpObjectExtra, int VarID, double *lpValue, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetStaticResult.htm"
source_hash: "c349ad1808c46fa9d34af1f8d1a22ee1c4eb2aac.html"
topics: [c-api, results, statics]
related_functions: ["C_GetStaticResult2.md", "C_CalculateStatics.md", "C_GetTimeHistory.md"]
---
# C_GetStaticResult

## Signature
```c
void C_GetStaticResult(
    TOrcFxAPIHandle ObjectHandle,
    const TObjectExtra *lpObjectExtra,
    int VarID,
    double *lpValue,
    int *lpStatus
);
```

## Description
> **Note**: `C_GetStaticResult` has been superseded by [[C_GetStaticResult2.md]]. We recommend that any new code you write uses [[C_GetStaticResult2.md]].

Call `C_GetStaticResult` to extract static results. This function must be called after calling [[C_CalculateStatics.md]] and before resetting the model (by loading a new model or changing the data).

Calling this function is equivalent to calling [[C_GetTimeHistory.md]] with the `PeriodNum` member of `lpPeriod` set to `pnStaticState`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object for which you want static results. See the `ObjectHandle` parameter of [[C_GetStaticResult2.md]]. |
| lpObjectExtra | const TObjectExtra* | IN | Points to a `TObjectExtra` variable which specifies additional information, e.g. where on the object results are required. Can be `NULL` if no additional information is needed. |
| VarID | int | IN | Specifies the OrcaFlex variable for which the results are requested. See the `VarID` parameter of [[C_GetStaticResult2.md]]. |
| lpValue | double* | OUT | Points to a variable which receives the result. See the `lpValue` parameter of [[C_GetStaticResult2.md]]. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. See the `lpStatus` parameter of [[C_GetStaticResult2.md]]. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The static result is returned via `lpValue`, and status via `lpStatus`. |

## Notes
- The Unicode function name is `C_GetStaticResultW` and the ANSI function name is `C_GetStaticResultA`.
- This function is superseded by [[C_GetStaticResult2.md]].

## See Also
- [[TObjectExtra.md]] -- structure specifying additional object information
- [[C_CalculateStatics.md]] -- calculates statics
- [[C_GetStaticResult2.md]] -- recommended function for extracting static results
