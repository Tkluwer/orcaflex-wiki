---
title: "C_GetSimulationDrawTime"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "double C_GetSimulationDrawTime(TOrcFxAPIHandle ModelHandle, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetSimulationDrawTime.htm"
source_hash: "f293098a5e6422c7695f3d75bc7f2921370a511f.html"
topics: [c-api, drawing, model]
related_functions: ["C_SetSimulationDrawTime.md", "C_CreateModel3DViewBitmap.md", "C_SaveModel3DViewBitmapToFile.md"]
---
# C_GetSimulationDrawTime

## Signature
```c
double C_GetSimulationDrawTime(
    TOrcFxAPIHandle ModelHandle,
    int *lpStatus
);
```

## Description
`C_GetSimulationDrawTime` retrieves the model's simulation draw time.

The simulation draw time controls the way drawing functions ([[C_CreateModel3DViewBitmap.md]], [[C_SaveModel3DViewBitmapToFile.md]], etc.) behave. These functions draw an OrcaFlex model and the simulation time used for this drawing is controlled by this function. This allows you to produce drawings of the OrcaFlex model at a number of different points of a simulation. The [[C_SetSimulationDrawTime.md]] function can be called to set the current value of simulation draw time.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| double | The current value of simulation draw time. See [[C_SetSimulationDrawTime.md]] for details. |

## Notes
The Unicode function name is `C_GetSimulationDrawTimeW` and the ANSI function name is `C_GetSimulationDrawTimeA`.

## See Also
- [[C_CreateModel3DViewBitmap.md]] -- creates a 3D view bitmap
- [[C_DrawModel3DViewToBitmapCanvas.md]] -- draws a 3D view to a bitmap canvas
- [[C_SaveModel3DViewBitmapMem.md]] -- saves a 3D view bitmap to memory
- [[C_SaveModel3DViewBitmapToFile.md]] -- saves a 3D view bitmap to a file
- [[C_SaveModel3DViewMetafileMem.md]] -- saves a 3D view metafile to memory
- [[C_SaveModel3DViewMetafileToFile.md]] -- saves a 3D view metafile to a file
- [[C_SetSimulationDrawTime.md]] -- sets the simulation draw time
