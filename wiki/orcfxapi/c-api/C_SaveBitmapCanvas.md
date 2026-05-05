---
title: "C_SaveBitmapCanvas"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SaveBitmapCanvas(TOrcFxAPIHandle CanvasHandle, const TBitmapCanvasSaveFormat *lpSaveFormat, LPCTSTR lpFileName, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SaveBitmapCanvas.htm"
source_hash: "4b71eb0637cd83c73ec1ad0017d9e19418696aad.html"
topics: [drawing, bitmap, canvas, file-output]
related_functions: ["C_SaveBitmapCanvasMem.md", "C_CreateBitmapCanvas.md", "C_CreateBitmapCanvasClone.md", "C_DrawModel3DViewToBitmapCanvas.md"]
---
# C_SaveBitmapCanvas

## Signature
```c
void C_SaveBitmapCanvas(
    TOrcFxAPIHandle CanvasHandle,
    const TBitmapCanvasSaveFormat *lpSaveFormat,
    LPCTSTR lpFileName,
    int *lpStatus
);
```

## Description
Call `C_SaveBitmapCanvas` to save a bitmap canvas to an image file.

**Unicode/ANSI**: The Unicode function name is `C_SaveBitmapCanvasW` and the ANSI function name is `C_SaveBitmapCanvasA`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| CanvasHandle | TOrcFxAPIHandle | IN | The canvas handle obtained by calling `C_CreateBitmapCanvas` or `C_CreateBitmapCanvasClone`. |
| lpSaveFormat | const TBitmapCanvasSaveFormat* | IN | Points to a structure that specifies the format of the file being saved. |
| lpFileName | LPCTSTR | IN | Points to a null-terminated string containing the name of the file to be saved. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[C_CreateBitmapCanvas.md]] -- create a bitmap canvas
- [[C_CreateBitmapCanvasClone.md]] -- clone a bitmap canvas
- [[C_DrawModel3DViewToBitmapCanvas.md]] -- draw a 3D view to the canvas
- [[C_SaveBitmapCanvasMem.md]] -- save canvas to memory instead of file
