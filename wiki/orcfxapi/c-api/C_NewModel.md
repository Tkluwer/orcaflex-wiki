---
title: "C_NewModel"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_NewModel(TOrcFxAPIHandle ModelHandle, const TNewModelParams *lpParams, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_NewModel.htm"
source_hash: "e48d4c02f31eec6eb432c397fb3ad5f74c3794a9.html"
topics: [model, model-type, variation, restart]
related_functions: ["TNewModelParams.md", "C_ClearModel.md"]
---
# C_NewModel

## Signature
```c
void C_NewModel(
    TOrcFxAPIHandle ModelHandle,
    const TNewModelParams *lpParams,
    int *lpStatus
);
```

## Description
`C_NewModel` removes all objects from the model and returns the general and environment data to their default values. The `lpParams` parameter determines the model type: standard, variation model or restart analysis.

Passing `NULL` or setting the `ModelType` field to `mtStandard` is equivalent to calling `C_ClearModel`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpParams | const TNewModelParams* | IN | Points to a structure of type `TNewModelParams` which determine the model type and parent model. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function does not return a value. Status is returned via lpStatus. |

## Notes
Once `C_NewModel` has been called, it is not possible to change the model type, with one exception. The model type can be changed from `mtVariation` or `mtRestart` to `mtStandard` by setting the integer data item named `ModelType` of the general data object:

```c
C_SetDataInteger(GeneralHandle, "ModelType", 0, mtStandard, &Status);
```

The model type can be obtained using the same data name:

```c
int modelType;
C_GetDataInteger(GeneralHandle, "ModelType", 0, &modelType, &Status);
```

- **Unicode**: The Unicode function name is `C_NewModelW` and the ANSI function name is `C_NewModelA`.

## See Also
- [[TNewModelParams.md]] — structure specifying model type and parent
- [[C_ClearModel.md]] — clear model and return to defaults
