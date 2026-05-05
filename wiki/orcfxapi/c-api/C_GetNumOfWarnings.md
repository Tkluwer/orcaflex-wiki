---
title: "C_GetNumOfWarnings"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "int C_GetNumOfWarnings(TOrcFxAPIHandle ModelHandle, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetNumOfWarnings.htm"
source_hash: "8f37cdd9d708b740e84ad6554ed7b3dbb462f0e8.html"
topics: [c-api, warnings, model]
related_functions: ["C_GetWarningText.md"]
---
# C_GetNumOfWarnings

## Signature
```c
int C_GetNumOfWarnings(
    TOrcFxAPIHandle ModelHandle,
    int *lpStatus
);
```

## Description
Call `C_GetNumOfWarnings` to find out how many warnings have been issued for a given model. This function needs to be called before any subsequent calls to `C_GetWarningText`.

**Note:** Warnings are only issued by OrcaFlex when a calculation has begun. Accordingly, if the model is in Reset state then no warnings will have been issued and this function will return 0.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| int | The number of warnings issued for the model in its current state. |

## See Also
- [[C_GetWarningText.md]] -- gets the text of a specific warning
