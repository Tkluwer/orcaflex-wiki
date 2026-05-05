---
title: "C_RegisterExternalFunctionResult"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_RegisterExternalFunctionResult(TExtFnInfo *lpExtFnInfo, TExtFnResultInfo *lpResultInfo, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_RegisterExternalFunctionResult.htm"
source_hash: "06152e0ce01797be9c19250b1c5802960b910535.html"
topics: [external-function, result-registration, callback]
related_functions: ["C_RecordExternalFunctionError.md"]
---
# C_RegisterExternalFunctionResult

## Signature
```c
void C_RegisterExternalFunctionResult(
    TExtFnInfo *lpExtFnInfo,
    TExtFnResultInfo *lpResultInfo,
    int *lpStatus
);
```

## Description
Call `C_RegisterExternalFunctionResult` only in response to an `eaRegisterResult` action to register an externally calculated result. The function should be called once for each result the external function supports.

The same `ResultID` may be used by several results, providing that each result has a unique name and the external function supports calculating the correct result. It is also valid to call this function more than once with identical `TExtFnResultInfo` values, any exact duplicates will be silently ignored.

**Unicode/ANSI**: The Unicode function name is `C_RegisterExternalFunctionResultW` and the ANSI function name is `C_RegisterExternalFunctionResultA`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| lpExtFnInfo | TExtFnInfo* | IN | This is a pointer to the data structure passed to an OrcaFlex External Function. |
| lpResultInfo | TExtFnResultInfo* | IN | A pointer to a `TExtFnResultInfo` structure defining the result to be registered. One result per call to `C_RegisterExternalFunctionResult`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[TExtFnInfo.md]] -- external function data structure
- [[TExtFnResultInfo.md]] -- result registration info structure
