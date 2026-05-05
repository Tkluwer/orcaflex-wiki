---
title: "C_DestroyBitmapCanvas"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_DestroyBitmapCanvas(TOrcFxAPIHandle CanvasHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_DestroyBitmapCanvas.htm"
source_hash: "f563bd3da8f0683ef5e439f54861414771afb73f.html"
topics: ["drawing", "bitmap", "canvas", "destroy"]
related_functions: ["C_CreateBitmapCanvas.md", "C_CreateBitmapCanvasClone.md"]
---
# C_DestroyBitmapCanvas

## Signature
```c
void C_DestroyBitmapCanvas(
    TOrcFxAPIHandle CanvasHandle,
    int *lpStatus
);
```

## Description
Call `C_DestroyBitmapCanvas` to free memory allocated by `C_CreateBitmapCanvas` or `C_CreateBitmapCanvasClone`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| CanvasHandle | TOrcFxAPIHandle | IN | The canvas handle obtained by calling `C_CreateBitmapCanvas` or `C_CreateBitmapCanvasClone`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_CreateBitmapCanvas.md]] -- creates a bitmap canvas
- [[C_CreateBitmapCanvasClone.md]] -- creates a cloned bitmap canvas
