---
title: "C_ResetModel"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_ResetModel(TOrcFxAPIHandle ModelHandle, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_ResetModel.htm"
source_hash: "7beee98897c4646f877dfe44f02fd99d93a7d617.html"
topics: [model, reset, state-management, calculation]
related_functions: ["C_GetModelState.md"]
---
# C_ResetModel

## Signature
```c
void C_ResetModel(
    TOrcFxAPIHandle ModelHandle,
    int *lpStatus
);
```

## Description
`C_ResetModel` discards any active calculation and returns the model to the `msReset` state.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[C_GetModelState.md]] -- query the current model state
