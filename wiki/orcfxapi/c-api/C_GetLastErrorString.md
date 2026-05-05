---
title: "C_GetLastErrorString"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "int C_GetLastErrorString(LPTSTR lpErrorString)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetLastErrorString.htm"
source_hash: "fb795447154f9afe29dc693babae6b53b1bbe654.html"
topics: [c-api, error-handling, string]
related_functions: []
---
# C_GetLastErrorString

## Signature
```c
int C_GetLastErrorString(
    LPTSTR lpErrorString
);
```

## Description
Call `C_GetLastErrorString` when another function returns results in an error; that is it returns a status value other than `stOK`. The function gives a textual description of this error.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| lpErrorString | LPTSTR | OUT | Points to a block of memory to receive the latest error string. The block of memory must be large enough for the error string. To find out how much memory to allocate call `C_GetLastErrorString` passing `NULL` as the `lpErrorString` parameter and use the return value to determine how much memory to allocate. |

## Returns
| Type | Description |
|------|-------------|
| int | The length of the latest error string (including the null-terminating character). If `lpErrorString` is `NULL`, this value can be used to allocate a properly sized buffer. |

## Notes
The Unicode function name is `C_GetLastErrorStringW` and the ANSI function name is `C_GetLastErrorStringA`.

## See Also
- (No closely related setter or complementary function.)
