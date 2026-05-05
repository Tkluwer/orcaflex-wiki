---
title: "C_SaveModel3DViewMetafileMem"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SaveModel3DViewMetafileMem(TOrcFxAPIHandle ModelHandle, const TViewParameters *lpViewParameters, TOrcFxAPIHandle *lpBufferHandle, int64_t *lpBufferLen, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SaveModel3DViewMetafileMem.htm"
source_hash: "78eeb5841a2312d14229ea0ad545d9f1490d2edb.html"
topics: [drawing, 3d-view, metafile, model, memory-output]
related_functions: ["C_SaveModel3DViewMetafileToFile.md", "C_GetDefaultViewParameters.md", "C_SetSimulationDrawTime.md", "TViewParameters.md"]
---
# C_SaveModel3DViewMetafileMem

## Signature
```c
void C_SaveModel3DViewMetafileMem(
    TOrcFxAPIHandle ModelHandle,
    const TViewParameters *lpViewParameters,
    TOrcFxAPIHandle *lpBufferHandle,
    int64_t *lpBufferLen,
    int *lpStatus
);
```

## Description
Call `C_SaveModel3DViewMetafileMem` to save an enhanced metafile containing an OrcaFlex 3D view of the specified model to memory.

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
This function requires that the calling thread is DPI aware.

In order to extract the contents of the buffer, you must follow the call to `C_SaveModel3DViewMetafileMem` with calls to `C_CopyBuffer` and `C_FreeBuffer`. Use the value returned in `lpBufferLen` to allocate a suitably sized buffer. Pass this to `C_CopyBuffer` to perform the copy. Finally, call `C_FreeBuffer` to free the buffer handle.

Such code typically looks like this:
```c
TOrcFxAPIHandle BufferHandle;
int64_t BufferLen;
int Status;
C_SaveModel3DViewMetafileMem(ModelHandle, &ViewParameters, &BufferHandle, &BufferLen, &Status);
unsigned char *lpBuffer = new unsigned char[BufferLen];
C_CopyBuffer(BufferHandle, lpBuffer, BufferLen, &Status);
C_FreeBuffer(BufferHandle, &Status);
// use lpBuffer
delete[] lpBuffer;
```
Note that, for the sake of brevity, error checking has been omitted from the above code.

## See Also
- [[TViewParameters.md]] -- view parameters struct
- [[C_SaveModel3DViewMetafileToFile.md]] -- save metafile to file
- [[C_GetDefaultViewParameters.md]] -- get default view parameters
- [[C_GetSimulationDrawTime.md]] -- get the current draw time
- [[C_SetSimulationDrawTime.md]] -- set the simulation draw time
- [[C_CopyBuffer.md]] -- copy buffer contents
- [[C_FreeBuffer.md]] -- free buffer handle
