---
title: "C_CreateBitmapCanvasClone"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_CreateBitmapCanvasClone(TOrcFxAPIHandle SourceCanvasHandle, TOrcFxAPIHandle *lpClonedCanvasHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_CreateBitmapCanvasClone.htm"
source_hash: "6ed366fb893ad8c7cb9c60dcc67aece509ce4b2d.html"
topics: ["drawing", "bitmap", "canvas", "clone"]
related_functions: ["C_CreateBitmapCanvas.md", "C_DestroyBitmapCanvas.md", "C_DrawModel3DViewToBitmapCanvas.md", "C_SaveBitmapCanvasMem.md", "C_SaveBitmapCanvas.md"]
---
# C_CreateBitmapCanvasClone

## Signature
```c
void C_CreateBitmapCanvasClone(
    TOrcFxAPIHandle SourceCanvasHandle,
    TOrcFxAPIHandle *lpClonedCanvasHandle,
    int *lpStatus
);
```

## Description
`C_CreateBitmapCanvasClone` is similar to `C_CreateBitmapCanvas` but it initialises the new bitmap canvas with the image from another bitmap canvas.

Once you have finished with the canvas, you must call `C_DestroyBitmapCanvas` to free memory allocated by `C_CreateBitmapCanvasClone`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| SourceCanvasHandle | TOrcFxAPIHandle | IN | The handle to the bitmap canvas whose image is to be copied. |
| lpClonedCanvasHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which the newly cloned canvas handle will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_CreateBitmapCanvas.md]] -- creates a new blank bitmap canvas
- [[C_DestroyBitmapCanvas.md]] -- destroys a bitmap canvas
- [[C_DrawModel3DViewToBitmapCanvas.md]] -- draws a 3D view snapshot onto the canvas
- [[C_SaveBitmapCanvasMem.md]] -- saves the canvas to memory
- [[C_SaveBitmapCanvas.md]] -- saves the canvas to a file
