---
title: "C_ClearModel"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_ClearModel(TOrcFxAPIHandle ModelHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_ClearModel.htm"
source_hash: "c9589b7043302d97924796b2e24e0dcfa940535a.html"
topics: ["general", "model", "clear", "reset"]
related_functions: ["C_CreateModel.md", "C_DestroyModel.md"]
---
# C_ClearModel

## Signature
```c
void C_ClearModel(
    TOrcFxAPIHandle ModelHandle,
    int *lpStatus
);
```

## Description
`C_ClearModel` removes all objects from the model and returns the general and environment data to their default values. This is equivalent to selecting **File | New** from OrcaFlex.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_CreateModel.md]] -- creates a new model
- [[C_DestroyModel.md]] -- destroys a model
