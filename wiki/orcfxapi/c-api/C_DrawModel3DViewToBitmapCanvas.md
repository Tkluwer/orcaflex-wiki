---
title: "C_DrawModel3DViewToBitmapCanvas"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_DrawModel3DViewToBitmapCanvas(TOrcFxAPIHandle CanvasHandle, TOrcFxAPIHandle ModelHandle, const TViewParameters *lpViewParameters, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_DrawModel3DViewToBitmapCanvas.htm"
source_hash: "cdef205f90d82dfa27c627b3ef30045536177c89.html"
topics: ["drawing", "bitmap", "canvas", "3d-view"]
related_functions: ["C_CreateBitmapCanvas.md", "C_CreateBitmapCanvasClone.md", "C_SaveBitmapCanvas.md", "C_SaveBitmapCanvasMem.md", "C_SetSimulationDrawTime.md", "C_GetDefaultViewParameters.md"]
---
# C_DrawModel3DViewToBitmapCanvas

## Signature
```c
void C_DrawModel3DViewToBitmapCanvas(
    TOrcFxAPIHandle CanvasHandle,
    TOrcFxAPIHandle ModelHandle,
    const TViewParameters *lpViewParameters,
    int *lpStatus
);
```

## Description
Call `C_DrawModel3DViewToBitmapCanvas` to add a snapshot image to an existing bitmap canvas.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| CanvasHandle | TOrcFxAPIHandle | IN | The canvas handle obtained by calling `C_CreateBitmapCanvas` or `C_CreateBitmapCanvasClone`. |
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model that defines the snapshot image. |
| lpViewParameters | const TViewParameters* | IN | Points to a structure containing the view parameters. Before calling `C_DrawModel3DViewToBitmapCanvas`, set the `Size` member of the `TViewParameters` data structure to `sizeof(TViewParameters)`. If this parameter is passed as `NULL` then default view parameters are used. These default parameters are the same as those returned by `C_GetDefaultViewParameters`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## Notes
- To draw a snapshot at a specific time in a simulation, call `C_SetSimulationDrawTime` before calling `C_DrawModel3DViewToBitmapCanvas`.
- The `Width` and `Height` members of `lpViewParameters` are ignored because the bitmap size is specified in the call to `C_CreateBitmapCanvas`.
- The `FileFormat` and `JpegCompressionQuality` members of `lpViewParameters` are ignored because they are specified in the `TBitmapCanvasSaveFormat` structure that is passed to `C_SaveBitmapCanvas` or `C_SaveBitmapCanvasMem`.

## See Also
- [[C_CreateBitmapCanvas.md]] -- creates a bitmap canvas
- [[C_CreateBitmapCanvasClone.md]] -- creates a cloned bitmap canvas
- [[C_SaveBitmapCanvas.md]] -- saves the canvas to file
- [[C_SaveBitmapCanvasMem.md]] -- saves the canvas to memory
- [[../structs/TBitmapCanvasSaveFormat.md]] -- save format options
