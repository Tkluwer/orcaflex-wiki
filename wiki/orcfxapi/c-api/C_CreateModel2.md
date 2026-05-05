---
title: "C_CreateModel2"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_CreateModel2(TOrcFxAPIHandle *lpModelHandle, const TCreateModelParams *lpCreateModelParams, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_CreateModel2.htm"
source_hash: "9ca02c99046a701c02f076813e70d9e611354faf.html"
topics: ["general", "model", "create"]
related_functions: ["C_CreateModel.md", "C_DestroyModel.md", "C_CalculateStatics.md", "C_DisableModule.md", "C_EnumerateObjects.md", "C_GetNumOfSamples.md", "C_GetSampleTimes.md", "C_LoadData.md", "C_LoadSimulation.md", "C_ObjectCalled.md", "C_SetProgressHandler.md"]
---
# C_CreateModel2

## Signature
```c
void C_CreateModel2(
    TOrcFxAPIHandle *lpModelHandle,
    const TCreateModelParams *lpCreateModelParams,
    int *lpStatus
);
```

## Description
`C_CreateModel2` creates an OrcaFlex model.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| lpModelHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which to store the handle of the newly created model. |
| lpCreateModelParams | const TCreateModelParams* | IN | Points to a structure containing parameters which determine how the model is created. If you do not wish to specify these parameters then pass `NULL` and default values will be used. Passing `NULL` is equivalent to calling `C_CreateModel`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## Notes
When you have finished using a model you must destroy it by calling `C_DestroyModel`.

## See Also
- [[C_CalculateStatics.md]] -- performs statics calculation on the model
- [[C_CreateModel.md]] -- creates a model (simpler variant)
- [[C_DestroyModel.md]] -- destroys the model
- [[C_DisableModule.md]] -- disables optional modules
- [[C_EnumerateObjects.md]] -- enumerates objects in the model
- [[C_GetNumOfSamples.md]] -- gets number of sample times
- [[C_GetSampleTimes.md]] -- gets sample times
- [[C_LoadData.md]] -- loads data from file
- [[C_LoadSimulation.md]] -- loads a simulation file
- [[C_ObjectCalled.md]] -- gets the name of an object
- [[C_SetProgressHandler.md]] -- sets the progress handler callback
