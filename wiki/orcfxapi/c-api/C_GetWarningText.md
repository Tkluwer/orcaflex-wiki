---
title: "C_GetWarningText"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "int C_GetWarningText(TOrcFxAPIHandle ModelHandle, int Index, int *lpStage, LPCTSTR lpWarningText, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetWarningText.htm"
source_hash: "8923741b0fb043273acc72d89b40b80b349fc5d1.html"
topics: [c-api, general, warnings]
related_functions: ["C_GetNumOfWarnings.md"]
---
# C_GetWarningText

## Signature
```c
int C_GetWarningText(
    TOrcFxAPIHandle ModelHandle,
    int Index,
    int *lpStage,
    LPCTSTR lpWarningText,
    int *lpStatus
);
```

## Description
Call `C_GetWarningText` to get the text of all the warnings issued for the given model. You should first call [[C_GetNumOfWarnings.md]] to find out how many warnings have been issued in total. Each individual warning can then be obtained by calling `C_GetWarningText` with an `Index` value in the range 0 to `C_GetNumOfWarnings - 1` inclusive.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| Index | int | IN | The index of the warning message, ranging from 0 to `C_GetNumOfWarnings - 1` inclusive. |
| lpStage | int* | OUT | Unused. Callers should pass `NULL`. |
| lpWarningText | LPCTSTR | OUT | Points to a block of memory to receive the warning string. The block of memory must be large enough for the warning string. To find out how much memory to allocate call `C_GetWarningText` passing `NULL` as the `lpWarningText` parameter and use the return value to determine how much memory to allocate. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| int | The length of the warning string (including the null-terminating character). |

## Unicode and ANSI
The Unicode function name is `C_GetWarningTextW` and the ANSI function name is `C_GetWarningTextA`.

## See Also
- [[C_GetNumOfWarnings.md]] -- gets the number of warnings issued for a model
