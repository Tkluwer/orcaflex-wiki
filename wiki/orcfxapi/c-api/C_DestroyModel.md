---
title: "C_DestroyModel"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_DestroyModel(TOrcFxAPIHandle ModelHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_DestroyModel.htm"
source_hash: "08a370264a1f46a5289b8d5cab4464ba8f900fca.html"
topics: ["general", "model", "destroy"]
related_functions: ["C_CreateModel.md", "C_CreateModel2.md"]
---
# C_DestroyModel

## Signature
```c
void C_DestroyModel(
    TOrcFxAPIHandle ModelHandle,
    int *lpStatus
);
```

## Description
`C_DestroyModel` disposes of the resources associated with an OrcaFlex model.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model to destroy. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_CreateModel.md]] -- creates a model
- [[C_CreateModel2.md]] -- creates a model with additional parameters
