---
title: "C_SaveBitmapCanvasMem"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SaveBitmapCanvasMem(TOrcFxAPIHandle CanvasHandle, const TBitmapCanvasSaveFormat *lpSaveFormat, TOrcFxAPIHandle *lpBufferHandle, int64_t *lpBufferLen, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SaveBitmapCanvasMem.htm"
source_hash: "fd1ac1e769ab61087c8001628ebc0b6c4a47bcdd.html"
topics: [drawing, bitmap, canvas, memory-output]
related_functions: ["C_SaveBitmapCanvas.md", "C_CreateBitmapCanvas.md", "C_CopyBuffer.md", "C_FreeBuffer.md"]
---
# C_SaveBitmapCanvasMem

## Signature
```c
void C_SaveBitmapCanvasMem(
    TOrcFxAPIHandle CanvasHandle,
    const TBitmapCanvasSaveFormat *lpSaveFormat,
    TOrcFxAPIHandle *lpBufferHandle,
    int64_t *lpBufferLen,
    int *lpStatus
);
```

## Description
Call `C_SaveBitmapCanvasMem` to save a bitmap canvas to an image in memory.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| CanvasHandle | TOrcFxAPIHandle | IN | The canvas handle obtained by calling `C_CreateBitmapCanvas` or `C_CreateBitmapCanvasClone`. |
| lpSaveFormat | const TBitmapCanvasSaveFormat* | IN | Points to a structure that specifies the format of the file being saved. |
| lpBufferHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which a handle to the saved buffer will be returned. |
| lpBufferLen | int64_t* | OUT | Points to a variable in which the length of the saved buffer will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## Remarks
In order to extract the contents of the buffer, you must follow the call to `C_SaveBitmapCanvasMem` with calls to `C_CopyBuffer` and `C_FreeBuffer`. Use the value returned in `lpBufferLen` to allocate a suitably sized buffer. Pass this to `C_CopyBuffer` to perform the copy. Finally, call `C_FreeBuffer` to free the buffer handle.

Such code typically looks like this:
```c
TOrcFxAPIHandle BufferHandle;
int64_t BufferLen;
int Status;
C_SaveBitmapCanvasMem(CanvasHandle, &SaveFormat, &BufferHandle, &BufferLen, &Status);
unsigned char *lpBuffer = new unsigned char[BufferLen];
C_CopyBuffer(BufferHandle, lpBuffer, BufferLen, &Status);
C_FreeBuffer(BufferHandle, &Status);
// use lpBuffer
delete[] lpBuffer;
```
Note that, for the sake of brevity, error checking has been omitted from the above code.

## See Also
- [[C_SaveBitmapCanvas.md]] -- save canvas to file
- [[C_CreateBitmapCanvas.md]] -- create a bitmap canvas
- [[C_CreateBitmapCanvasClone.md]] -- clone a bitmap canvas
- [[C_DrawModel3DViewToBitmapCanvas.md]] -- draw 3D view to canvas
- [[C_CopyBuffer.md]] -- copy buffer contents to caller memory
- [[C_FreeBuffer.md]] -- free the buffer handle
