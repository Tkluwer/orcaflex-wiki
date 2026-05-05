---
title: "C_EndDataChange"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_EndDataChange(TOrcFxAPIHandle ObjectHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_EndDataChange.htm"
source_hash: "2757644d310690708e82b4ad39655bf12b0bb579.html"
topics: ["data", "performance", "batch"]
related_functions: ["C_BeginDataChange.md"]
---
# C_EndDataChange

## Signature
```c
void C_EndDataChange(
    TOrcFxAPIHandle ObjectHandle,
    int *lpStatus
);
```

## Description
`C_EndDataChange` is used in combination with `C_BeginDataChange`, as described in the documentation for `C_BeginDataChange`. It completes the batched data change and triggers the postponed re-calculation of internal derived data.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object which owns the data. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_BeginDataChange.md]] -- begins a batched data change session
