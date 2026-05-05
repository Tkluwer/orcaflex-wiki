---
title: "C_ViewFilterAddItem"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_ViewFilterAddItem(TOrcFxAPIHandle FilterHandle, LPCTSTR lpPropertyName, LPCTSTR lpAction, LPCTSTR lpNamePattern, LPCTSTR lpTypePattern, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_ViewFilterAddItem.htm"
source_hash: "cc6f55fb1003defc327b2e7f9f9c826dcd1b9f0c.html"
topics: [view, filter, drawing, add-item]
related_functions: ["C_CreateViewFilter.md", "C_DestroyViewFilter.md"]
---
# C_ViewFilterAddItem

## Signature
```c
void C_ViewFilterAddItem(
    TOrcFxAPIHandle FilterHandle,
    LPCTSTR lpPropertyName,
    LPCTSTR lpAction,
    LPCTSTR lpNamePattern,
    LPCTSTR lpTypePattern,
    int *lpStatus
);
```

## Description
`C_ViewFilterAddItem` adds a filter item to a view filter object.

**Unicode/ANSI**: The Unicode function name is `C_ViewFilterAddItemW` and the ANSI function name is `C_ViewFilterAddItemA`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| FilterHandle | TOrcFxAPIHandle | IN | The handle of the view filter object. |
| lpPropertyName | LPCTSTR | IN | The property name text value that defines a view filter item. |
| lpAction | LPCTSTR | IN | The action text value that defines a view filter item. |
| lpNamePattern | LPCTSTR | IN | The name pattern text value that defines a view filter item. |
| lpTypePattern | LPCTSTR | IN | The type pattern text value that defines a view filter item. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[C_CreateViewFilter.md]] -- create a view filter
- [[C_DestroyViewFilter.md]] -- destroy a view filter
