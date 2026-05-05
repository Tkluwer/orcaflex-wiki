---
title: "C_SaveFatigueMem"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SaveFatigue(TOrcFxAPIHandle FatigueHandle, int DataFileType, TOrcFxAPIHandle *lpBufferHandle, int64_t *lpBufferLen, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SaveFatigueMem.htm"
source_hash: "d9ac8e224f469e7ab0b86cd27a8a8445c1fe9526.html"
topics: [save, fatigue, analysis, memory-output]
related_functions: ["C_SaveFatigue.md", "C_LoadFatigueMem.md", "C_CopyBuffer.md", "C_FreeBuffer.md"]
---
# C_SaveFatigueMem

## Signature
```c
void C_SaveFatigue(
    TOrcFxAPIHandle FatigueHandle,
    int DataFileType,
    TOrcFxAPIHandle *lpBufferHandle,
    int64_t *lpBufferLen,
    int *lpStatus
);
```

## Description
Call `C_SaveFatigueMem` to save a fatigue analysis to memory.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| FatigueHandle | TOrcFxAPIHandle | IN | The fatigue analysis handle returned by `C_CreateFatigue`. |
| DataFileType | int | IN | Either `dftBinary` or `dftText`, to indicate whether to save the data in binary or text format. |
| lpBufferHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which a handle to the saved buffer will be returned. |
| lpBufferLen | int64_t* | OUT | Points to a variable in which the length of the saved buffer will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## Remarks
In order to extract the contents of the buffer, you must follow the call to `C_SaveFatigueMem` with calls to `C_CopyBuffer` and `C_FreeBuffer`. Use the value returned in `lpBufferLen` to allocate a suitably sized buffer. Pass this to `C_CopyBuffer` to perform the copy. Finally, call `C_FreeBuffer` to free the buffer handle.

Such code typically looks like this:
```c
TOrcFxAPIHandle BufferHandle;
int64_t BufferLen;
int Status;
C_SaveFatigueMem(FatigueHandle, DataFileType, &BufferHandle, &BufferLen, &Status);
unsigned char *lpBuffer = new unsigned char[BufferLen];
C_CopyBuffer(BufferHandle, lpBuffer, BufferLen, &Status);
C_FreeBuffer(BufferHandle, &Status);
// use lpBuffer
delete[] lpBuffer;
```
Note that, for the sake of brevity, error checking has been omitted from the above code.

## See Also
- [[C_SaveFatigue.md]] -- save fatigue to file
- [[C_CopyBuffer.md]] -- copy buffer contents
- [[C_FreeBuffer.md]] -- free buffer handle
- [[C_LoadFatigueMem.md]] -- load fatigue from memory
