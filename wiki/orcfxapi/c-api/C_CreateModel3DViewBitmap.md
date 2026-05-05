---
title: "C_CreateModel3DViewBitmap"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_CreateModel3DViewBitmap(TOrcFxAPIHandle ModelHandle, const TViewParameters *lpViewParameters, HBITMAP *lpBitmap, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_CreateModel3DViewBitmap.htm"
source_hash: "30cc4a978d3abd716784ab42463b62d872ad0ece.html"
topics: ["drawing", "bitmap", "3d-view"]
related_functions: ["C_DrawModel3DViewToBitmapCanvas.md", "C_GetDefaultViewParameters.md", "C_GetSimulationDrawTime.md", "C_SaveModel3DViewBitmapMem.md", "C_SaveModel3DViewBitmapToFile.md", "C_SetSimulationDrawTime.md"]
---
# C_CreateModel3DViewBitmap

## Signature
```c
void C_CreateModel3DViewBitmap(
    TOrcFxAPIHandle ModelHandle,
    const TViewParameters *lpViewParameters,
    HBITMAP *lpBitmap,
    int *lpStatus
);
```

## Description
Call `C_CreateModel3DViewBitmap` to create a handle to a Windows bitmap containing an OrcaFlex 3D View of the specified model. This bitmap handle can then be used, for example, to draw the bitmap on a Window.

The `C_SetSimulationDrawTime` function can be used to control the way this function behaves. It allows you to produce drawings of the OrcaFlex model at a number of different points of a simulation.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpViewParameters | const TViewParameters* | IN | Points to a structure containing the view parameters. Before calling the `C_CreateModel3DViewBitmap` function, set the `Size` member of the `TViewParameters` data structure to `sizeof(TViewParameters)`. If this parameter is passed as `NULL` then default view parameters are used. These default parameters are the same as those returned by `C_GetDefaultViewParameters`. |
| lpBitmap | HBITMAP* | OUT | Points to a variable in which the bitmap handle will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## Notes
If the function is successful the `lpBitmap` will point to a bitmap handle. It is the responsibility of the caller to delete this bitmap handle when it is no longer needed by calling the Windows function `DeleteObject`. Failure to do this will result in a Windows resource leak.

## See Also
- [[../structs/TViewParameters.md]] -- structure for view parameters
- [[C_DrawModel3DViewToBitmapCanvas.md]] -- draws 3D view to a bitmap canvas
- [[C_GetDefaultViewParameters.md]] -- gets default view parameters
- [[C_GetSimulationDrawTime.md]] -- gets the current simulation draw time
- [[C_SaveModel3DViewBitmapMem.md]] -- saves bitmap to memory
- [[C_SaveModel3DViewBitmapToFile.md]] -- saves bitmap to file
- [[C_SetSimulationDrawTime.md]] -- sets the simulation draw time
