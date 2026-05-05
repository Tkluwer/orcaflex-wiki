---
title: "C_SaveModel3DViewBitmapToFile"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SaveModel3DViewBitmapToFile(TOrcFxAPIHandle ModelHandle, const TViewParameters *lpViewParameters, LPCTSTR lpFileName, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SaveModel3DViewBitmapToFile.htm"
source_hash: "b1b6cabdc64b41b7d67c2048a5a8190110a99239.html"
topics: [drawing, 3d-view, bitmap, model, file-output]
related_functions: ["C_SaveModel3DViewBitmapMem.md", "C_CreateModel3DViewBitmap.md", "C_GetDefaultViewParameters.md", "C_SetSimulationDrawTime.md", "TViewParameters.md"]
---
# C_SaveModel3DViewBitmapToFile

## Signature
```c
void C_SaveModel3DViewBitmapToFile(
    TOrcFxAPIHandle ModelHandle,
    const TViewParameters *lpViewParameters,
    LPCTSTR lpFileName,
    int *lpStatus
);
```

## Description
Call `C_SaveModel3DViewBitmapToFile` to save a bitmap containing an OrcaFlex 3D View of the specified model to file. The format is specified by the `FileFormat` member of `TViewParameters`.

The `C_SetSimulationDrawTime` function can be used to control the way this function behaves. It allows you to produce drawings of the OrcaFlex model at a number of different points of a simulation. See `C_SetSimulationDrawTime` for details.

**Unicode/ANSI**: The Unicode function name is `C_SaveModel3DViewBitmapToFileW` and the ANSI function name is `C_SaveModel3DViewBitmapToFileA`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpViewParameters | const TViewParameters* | IN | Points to a structure containing the view parameters. Before calling, set the `Size` member to `sizeof(TViewParameters)`. If `NULL`, default view parameters are used (same as returned by `C_GetDefaultViewParameters`). |
| lpFileName | LPCTSTR | IN | Points to a null-terminated string containing the name of the file to be saved. Note that existing files will be overwritten. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[TViewParameters.md]] -- view parameters struct
- [[C_SaveModel3DViewBitmapMem.md]] -- save bitmap to memory
- [[C_CreateModel3DViewBitmap.md]] -- create a 3D view bitmap
- [[C_DrawModel3DViewToBitmapCanvas.md]] -- draw 3D view to bitmap canvas
- [[C_GetDefaultViewParameters.md]] -- get default view parameters
- [[C_GetSimulationDrawTime.md]] -- get the current draw time
- [[C_SetSimulationDrawTime.md]] -- set the simulation draw time
