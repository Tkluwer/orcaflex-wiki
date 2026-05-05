---
title: "C_CreateBitmapCanvas"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_CreateBitmapCanvas(int Width, int Height, TOrcFxAPIHandle *lpCanvasHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_CreateBitmapCanvas.htm"
source_hash: "2eeee126109e2280f601259b54cd9551269c9ee8.html"
topics: ["drawing", "bitmap", "canvas"]
related_functions: ["C_CreateBitmapCanvasClone.md", "C_DestroyBitmapCanvas.md", "C_DrawModel3DViewToBitmapCanvas.md", "C_SaveBitmapCanvasMem.md", "C_SaveBitmapCanvas.md"]
---
# C_CreateBitmapCanvas

## Signature
```c
void C_CreateBitmapCanvas(
    int Width,
    int Height,
    TOrcFxAPIHandle *lpCanvasHandle,
    int *lpStatus
);
```

## Description
`C_CreateBitmapCanvas` is used to create a bitmap image formed from multiple snapshots from one or more models. This functionality is used by making a sequence of function calls in this pattern:

1. `C_CreateBitmapCanvas` specifying the bitmap width and height.
2. Multiple calls to `C_DrawModel3DViewToBitmapCanvas`, once for each snapshot.
3. `C_SaveBitmapCanvas` or `C_SaveBitmapCanvasMem` to save the final bitmap.
4. `C_DestroyBitmapCanvas` to free memory allocated by `C_CreateBitmapCanvas`.

As indicated above, you can make a single call to `C_CreateBitmapCanvas` followed by calls to `C_DrawModel3DViewToBitmapCanvas`, `C_SaveBitmapCanvas` or `C_SaveBitmapCanvasMem` using the canvas handle obtained from `C_CreateBitmapCanvas`.

Once you have finished with the canvas, you must call `C_DestroyBitmapCanvas` to free memory allocated by `C_CreateBitmapCanvas`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| Width | int | IN | Defines the width of the bitmap in pixels. |
| Height | int | IN | Defines the height of the bitmap in pixels. |
| lpCanvasHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which the canvas handle will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_CreateBitmapCanvasClone.md]] -- creates a canvas clone from an existing canvas
- [[C_DestroyBitmapCanvas.md]] -- destroys a bitmap canvas
- [[C_DrawModel3DViewToBitmapCanvas.md]] -- draws a 3D view snapshot onto the canvas
- [[C_SaveBitmapCanvasMem.md]] -- saves the canvas to memory
- [[C_SaveBitmapCanvas.md]] -- saves the canvas to a file
