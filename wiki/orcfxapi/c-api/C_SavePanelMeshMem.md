---
title: "C_SavePanelMeshMem"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SavePanelMeshMem(int PanelCount, TPanel *lpPanels, int Format, void *lpHeader, TOrcFxAPIHandle *lpBufferHandle, int64_t *lpBufferLen, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SavePanelMeshMem.htm"
source_hash: "c22ab614a703ff51b3dc042816700cb814b47460.html"
topics: [save, panel-mesh, memory-output, wamit, gdf]
related_functions: ["C_SavePanelMesh.md", "C_CreatePanelMesh2.md", "TWamitGdfHeader.md", "C_CopyBuffer.md", "C_FreeBuffer.md"]
---
# C_SavePanelMeshMem

## Signature
```c
void C_SavePanelMeshMem(
    int PanelCount,
    TPanel *lpPanels,
    int Format,
    void *lpHeader,
    TOrcFxAPIHandle *lpBufferHandle,
    int64_t *lpBufferLen,
    int *lpStatus
);
```

## Description
Call `C_SavePanelMeshMem` to save a panel mesh to memory.

**Unicode/ANSI**: The Unicode function name is `C_SavePanelMeshMemW` and the ANSI function name is `C_SavePanelMeshMemA`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| PanelCount | int | IN | The number of panels to be exported, $N$. |
| lpPanels | TPanel* | IN | Points to an array of length $N$ which contains the panels to be saved. |
| Format | int | IN | The panel mesh file format. The only supported format is `mfWamitGdf`. |
| lpHeader | void* | IN | Points to a structure containing additional information to be written alongside the panels. Because WAMIT GDF is the only supported format, this parameter must be a pointer to a `TWamitGdfHeader` structure. |
| lpBufferHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which a handle to the saved buffer will be returned. |
| lpBufferLen | int64_t* | OUT | Points to a variable in which the length of the saved buffer will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## Remarks
In order to extract the contents of the buffer, you must follow the call to `C_SavePanelMeshMem` with calls to `C_CopyBuffer` and `C_FreeBuffer`. Use the value returned in `lpBufferLen` to allocate a suitably sized buffer. Pass this to `C_CopyBuffer` to perform the copy. Finally, call `C_FreeBuffer` to free the buffer handle.

Such code typically looks like this:
```c
TOrcFxAPIHandle BufferHandle;
int64_t BufferLen;
int Status;
C_SavePanelMeshMem(PanelCount, Panels, mfWamitGdf, &WamitGdfHeader, &BufferHandle, &BufferLen, &Status);
unsigned char *lpBuffer = new unsigned char[BufferLen];
C_CopyBuffer(BufferHandle, lpBuffer, BufferLen, &Status);
C_FreeBuffer(BufferHandle, &Status);
// use lpBuffer
delete[] lpBuffer;
```
Note that, for the sake of brevity, error checking has been omitted from the above code.

## See Also
- [[TWamitGdfHeader.md]] -- WAMIT GDF header struct
- [[C_CreatePanelMesh2.md]] -- create a panel mesh
- [[C_SavePanelMesh.md]] -- save panel mesh to file
- [[C_CopyBuffer.md]] -- copy buffer contents
- [[C_FreeBuffer.md]] -- free buffer handle
