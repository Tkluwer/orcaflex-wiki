---
title: "C_CreateViewFilter"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_CreateViewFilter(TOrcFxAPIHandle *lpFilterHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_CreateViewFilter.htm"
source_hash: "9dad7b86ff800688917ea693dd478e214ce3af72.html"
topics: ["drawing", "view-filter"]
related_functions: ["C_DestroyViewFilter.md", "C_ViewFilterAddItem.md"]
---
# C_CreateViewFilter

## Signature
```c
void C_CreateViewFilter(
    TOrcFxAPIHandle *lpFilterHandle,
    int *lpStatus
);
```

## Description
`C_CreateViewFilter` is used to create a view filter object. This is used in conjunction with the `TViewParameters` struct to control which components of a model are drawn.

Once you have finished with the filter, you must call `C_DestroyViewFilter` to free memory allocated by `C_CreateViewFilter`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| lpFilterHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which the filter handle will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[../structs/TViewParameters.md]] -- view parameters structure that uses the filter
- [[C_DestroyViewFilter.md]] -- destroys the view filter
- [[C_ViewFilterAddItem.md]] -- adds items to the view filter
