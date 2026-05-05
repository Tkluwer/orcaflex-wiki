---
title: "C_CreateModel"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_CreateModel(TOrcFxAPIHandle *lpModelHandle, HWND hCaller, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_CreateModel.htm"
source_hash: "dfc640eb70d6867153016b4f142e9622fece549d.html"
topics: ["general", "model", "create"]
related_functions: ["C_CreateModel2.md", "C_DestroyModel.md", "C_CalculateStatics.md", "C_DisableModule.md", "C_EnumerateObjects.md", "C_GetNumOfSamples.md", "C_GetSampleTimes.md", "C_LoadData.md", "C_LoadSimulation.md", "C_ObjectCalled.md", "C_SetProgressHandler.md"]
---
# C_CreateModel

## Signature
```c
void C_CreateModel(
    TOrcFxAPIHandle *lpModelHandle,
    HWND hCaller,
    int *lpStatus
);
```

## Description
`C_CreateModel` creates an OrcaFlex model.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| lpModelHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which to store the handle of the newly created model. |
| hCaller | HWND | IN | This parameter is ignored -- 0 should be passed. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## Notes
When you have finished using a model you must destroy it by calling `C_DestroyModel`.

## See Also
- [[C_CalculateStatics.md]] -- performs statics calculation on the model
- [[C_CreateModel2.md]] -- creates a model with additional parameters
- [[C_DestroyModel.md]] -- destroys the model
- [[C_DisableModule.md]] -- disables optional modules
- [[C_EnumerateObjects.md]] -- enumerates objects in the model
- [[C_GetNumOfSamples.md]] -- gets number of sample times
- [[C_GetSampleTimes.md]] -- gets sample times
- [[C_LoadData.md]] -- loads data from file
- [[C_LoadSimulation.md]] -- loads a simulation file
- [[C_ObjectCalled.md]] -- gets the name of an object
- [[C_SetProgressHandler.md]] -- sets the progress handler callback
