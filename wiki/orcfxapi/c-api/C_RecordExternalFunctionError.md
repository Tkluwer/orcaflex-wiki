---
title: "C_RecordExternalFunctionError"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_RecordExternalFunctionError(TExtFnInfo *lpExtFnInfo, LPCTSTR lpErrorString, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_RecordExternalFunctionError.htm"
source_hash: "393298c8afa6e0b440fc72a6e0698723913b0df5.html"
topics: [external-function, error-reporting, callback]
related_functions: ["C_RegisterExternalFunctionResult.md"]
---
# C_RecordExternalFunctionError

## Signature
```c
void C_RecordExternalFunctionError(
    TExtFnInfo *lpExtFnInfo,
    LPCTSTR lpErrorString,
    int *lpStatus
);
```

## Description
`C_RecordExternalFunctionError` should be called when an external function calculation fails. An error string is provided to `C_RecordExternalFunctionError` which in turn is reported by OrcaFlex. This can be used to provide feedback as to what went wrong with the calculation.

You should call `C_RecordExternalFunctionError` from the implementation of your external function.

**Unicode/ANSI**: The Unicode function name is `C_RecordExternalFunctionErrorW` and the ANSI function name is `C_RecordExternalFunctionErrorA`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| lpExtFnInfo | TExtFnInfo* | IN | Points to the data structure which was passed to an OrcaFlex External Function. |
| lpErrorString | LPCTSTR | IN | A null-terminated string describing the error. This string is included in the error message reported by OrcaFlex and it should be as informative as possible to help the user understand the reason for the failure. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. See the OrcFxAPI status codes for possible values. |

## See Also
- [[TExtFnInfo.md]] -- data structure passed to external functions
