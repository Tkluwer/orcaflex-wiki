---
title: "C_GetCallerLong"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "INT_PTR C_GetCallerLong(TOrcFxAPIHandle ObjectHandle, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetCallerLong.htm"
source_hash: "f038ca294a27a25bcc6249f7ed43efae283e721d.html"
topics: [c-api, caller-data, handle]
related_functions: ["C_SetCallerLong.md", "C_GetNamedValue.md", "C_SetNamedValue.md"]
---
# C_GetCallerLong

## Signature
```c
INT_PTR C_GetCallerLong(
    TOrcFxAPIHandle ObjectHandle,
    int *lpStatus
);
```

## Description
`C_GetCallerLong` returns the caller defined value associated with an object handle. This value is set by `C_SetCallerLong`. A typical use of the caller long is to store a pointer to information associated with the object.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of an object. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| INT_PTR | The caller long value associated with the object handle. |

## See Also
- [[C_SetCallerLong.md]] -- sets the caller defined value
- [[C_GetNamedValue.md]] -- retrieves a named value
- [[C_SetNamedValue.md]] -- sets a named value
