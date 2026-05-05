---
title: "C_ModifyModel"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_ModifyModel(TOrcFxAPIHandle ModelHandle, int Action, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_ModifyModel.htm"
source_hash: "2cd3965bdd998daa29562c1b8a358b3eeba6a152.html"
topics: [model, modify, cleanup, types, data-sources]
related_functions: []
---
# C_ModifyModel

## Signature
```c
void C_ModifyModel(
    TOrcFxAPIHandle ModelHandle,
    int Action,
    int *lpStatus
);
```

## Description
Call `C_ModifyModel` to perform pre-defined modifications to the specified model.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| Action | int | IN | Identifies the modification to be performed. Can be one of the following values: `modifyModelActionDeleteUnusedTypes` — delete any types (e.g. line types, clump types etc.) that are not in use; `modifyModelActionDeleteUnusedVariableDataSources` — delete any variable data sources that are not in use. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function does not return a value. Status is returned via lpStatus. |
