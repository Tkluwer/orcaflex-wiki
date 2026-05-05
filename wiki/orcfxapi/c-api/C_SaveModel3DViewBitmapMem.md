---
title: "C_SaveModel3DViewBitmapMem"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SaveModel3DViewBitmapMem(TOrcFxAPIHandle ModelHandle, const TViewParameters *lpViewParameters, TOrcFxAPIHandle *lpBufferHandle, int64_t *lpBufferLen, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SaveModel3DViewBitmapMem.htm"
source_hash: "bc93a1038835285954739d6414d76e01dc7381da.html"
topics: [drawing, 3d-view, bitmap, model, memory-output]
related_functions: ["C_SaveModel3DViewBitmapToFile.md", "C_CreateModel3DViewBitmap.md", "C_GetDefaultViewParameters.md", "C_SetSimulationDrawTime.md", "TViewParameters.md"]
---
# C_SaveModel3DViewBitmapMem

## Signature
```c
void C_SaveModel3DViewBitmapMem(
    TOrcFxAPIHandle ModelHandle,
    const TViewParameters *lpViewParameters,
    TOrcFxAPIHandle *lpBufferHandle,
    int64_t *lpBufferLen,
    int *lpStatus
);
```

## Description
Call `C_SaveModel3DViewBitmapMem` to save a bitmap containing an OrcaFlex 3D View of the specified model to memory. The format is specified by the `FileFormat` member of `TViewParameters`.

The `C_SetSimulationDrawTime` function can be used to control the way this function behaves. It allows you to produce drawings of the OrcaFlex model at a number of different points of a simulation. See `C_SetSimulationDrawTime` for details.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpViewParameters | const TViewParameters* | IN | Points to a structure containing the view parameters. Before calling, set the `Size` member to `sizeof(TViewParameters)`. If `NULL`, default view parameters are used (same as returned by `C_GetDefaultViewParameters`). |
| lpBufferHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which a handle to the saved buffer will be returned. |
| lpBufferLen | int64_t* | OUT | Points to a variable in which the length of the saved buffer will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## Remarks
In order to extract the contents of the buffer, you must follow the call to `C_SaveModel3DViewBitmapMem` with calls to `C_CopyBuffer` and `C_FreeBuffer`. Use the value returned in `lpBufferLen` to allocate a suitably sized buffer. Pass this to `C_CopyBuffer` to perform the copy. Finally, call `C_FreeBuffer` to free the buffer handle.

Such code typically looks like this:
```c
TOrcFxAPIHandle BufferHandle;
int64_t BufferLen;
int Status;
C_SaveModel3DViewBitmapMem(ModelHandle, &ViewParameters, &BufferHandle, &BufferLen, &Status);
unsigned char *lpBuffer = new unsigned char[BufferLen];
C_CopyBuffer(BufferHandle, lpBuffer, BufferLen, &Status);
C_FreeBuffer(BufferHandle, &Status);
// use lpBuffer
delete[] lpBuffer;
```
Note that, for the sake of brevity, error checking has been omitted from the above code.

## See Also
- [[TViewParameters.md]] -- view parameters struct
- [[C_SaveModel3DViewBitmapToFile.md]] -- save bitmap to file
- [[C_CreateModel3DViewBitmap.md]] -- create a 3D view bitmap
- [[C_DrawModel3DViewToBitmapCanvas.md]] -- draw 3D view to bitmap canvas
- [[C_GetDefaultViewParameters.md]] -- get default view parameters
- [[C_GetSimulationDrawTime.md]] -- get the current draw time
- [[C_SetSimulationDrawTime.md]] -- set the simulation draw time
- [[C_CopyBuffer.md]] -- copy buffer contents
- [[C_FreeBuffer.md]] -- free buffer handle
