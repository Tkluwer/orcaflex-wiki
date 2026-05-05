---
title: "C_NewDiffraction"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_NewDiffraction(TOrcFxAPIHandle DiffractionHandle, const TNewModelParams *lpParams, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_NewDiffraction.htm"
source_hash: "790ea1173c9c9cd618226241a39c667cee94003b.html"
topics: [diffraction, model-type, variation, restart, orcawave]
related_functions: ["TNewModelParams.md", "C_ClearDiffraction.md"]
---
# C_NewDiffraction

## Signature
```c
void C_NewDiffraction(
    TOrcFxAPIHandle DiffractionHandle,
    const TNewModelParams *lpParams,
    int *lpStatus
);
```

## Description
`C_NewDiffraction` returns all data to their default values. The `lpParams` parameter determines the model type: standard, variation model or restart analysis.

Passing `NULL` or setting the `ModelType` field to `mtStandard` is equivalent to calling `C_ClearDiffraction`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| DiffractionHandle | TOrcFxAPIHandle | IN | The diffraction handle returned by `C_CreateDiffraction`. |
| lpParams | const TNewModelParams* | IN | Points to a structure of type `TNewModelParams` which determine the model type and parent model. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function does not return a value. Status is returned via lpStatus. |

## Notes
Once `C_NewDiffraction` has been called, it is not possible to change the model type, with one exception. The model type can be changed from `mtVariation` or `mtRestart` to `mtStandard` by setting the integer data item named `ModelType` of the diffraction object:

```c
C_SetDataInteger(DiffractionHandle, "ModelType", 0, mtStandard, &Status);
```

The model type can be obtained using the same data name:

```c
int modelType;
C_GetDataInteger(DiffractionHandle, "ModelType", 0, &modelType, &Status);
```

- **Unicode**: The Unicode function name is `C_NewDiffractionW` and the ANSI function name is `C_NewDiffractionA`.

## See Also
- [[TNewModelParams.md]] — structure specifying model type and parent
- [[C_ClearDiffraction.md]] — return diffraction data to defaults
