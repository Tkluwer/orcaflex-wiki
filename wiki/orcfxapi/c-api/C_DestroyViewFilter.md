---
title: "C_DestroyViewFilter"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_DestroyViewFilter(TOrcFxAPIHandle FilterHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_DestroyViewFilter.htm"
source_hash: "8d07fe95c301d6f302ef03fa4b05b2b78c79acc3.html"
topics: ["drawing", "view-filter", "destroy"]
related_functions: ["C_CreateViewFilter.md"]
---
# C_DestroyViewFilter

## Signature
```c
void C_DestroyViewFilter(
    TOrcFxAPIHandle FilterHandle,
    int *lpStatus
);
```

## Description
`C_DestroyViewFilter` disposes of the resources associated with a view filter object.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| FilterHandle | TOrcFxAPIHandle | IN | The handle of the view filter object to destroy. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_CreateViewFilter.md]] -- creates a view filter object
