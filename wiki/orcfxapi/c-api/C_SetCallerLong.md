---
title: "C_SetCallerLong"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SetCallerLong(TOrcFxAPIHandle ObjectHandle, INT_PTR CallerLong, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SetCallerLong.htm"
source_hash: "0fa36884aae48c4b976806be7e1ede4ab938423c.html"
topics: [set, caller-long, state, pointer-storage]
related_functions: ["C_GetCallerLong.md", "C_GetNamedValue.md", "C_SetNamedValue.md"]
---
# C_SetCallerLong

## Signature
```c
void C_SetCallerLong(
    TOrcFxAPIHandle ObjectHandle,
    INT_PTR CallerLong,
    int *lpStatus
);
```

## Description
`C_SetCallerLong` sets the caller defined value associated with an object handle. This value can be retrieved by `C_GetCallerLong`. A typical use of the caller long is to store a pointer to information associated with the object.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of an object. |
| CallerLong | INT_PTR | IN | The new value of caller long. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[C_GetCallerLong.md]] -- retrieve the caller long value
- [[C_GetNamedValue.md]] -- get a named value from the object's table
- [[C_SetNamedValue.md]] -- set a named value in the object's table
