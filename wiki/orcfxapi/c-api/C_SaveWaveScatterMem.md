---
title: "C_SaveWaveScatterMem"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SaveWaveScatterMem(TOrcFxAPIHandle WaveScatterHandle, int DataFileType, TOrcFxAPIHandle *lpBufferHandle, int64_t *lpBufferLen, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SaveWaveScatterMem.htm"
source_hash: "e64ef2fd969bcc343c883e1c07d04da03dd2f7e6.html"
topics: [save, wave-scatter, memory-output]
related_functions: ["C_SaveWaveScatter.md", "C_LoadWaveScatterMem.md", "C_CopyBuffer.md", "C_FreeBuffer.md"]
---
# C_SaveWaveScatterMem

## Signature
```c
void C_SaveWaveScatterMem(
    TOrcFxAPIHandle WaveScatterHandle,
    int DataFileType,
    TOrcFxAPIHandle *lpBufferHandle,
    int64_t *lpBufferLen,
    int *lpStatus
);
```

## Description
Call `C_SaveWaveScatterMem` to save wave scatter data to memory.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| WaveScatterHandle | TOrcFxAPIHandle | IN | The wave scatter handle returned by `C_CreateWaveScatter`. |
| DataFileType | int | IN | Must be `dftBinary`. |
| lpBufferHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which a handle to the saved buffer will be returned. |
| lpBufferLen | int64_t* | OUT | Points to a variable in which the length of the saved buffer will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## Remarks
In order to extract the contents of the buffer, you must follow the call to `C_SaveWaveScatterMem` with calls to `C_CopyBuffer` and `C_FreeBuffer`. Use the value returned in `lpBufferLen` to allocate a suitably sized buffer. Pass this to `C_CopyBuffer` to perform the copy. Finally, call `C_FreeBuffer` to free the buffer handle.

Such code typically looks like this:
```c
TOrcFxAPIHandle BufferHandle;
int64_t BufferLen;
int Status;
C_SaveWaveScatterMem(WaveScatterHandle, DataFileType, &BufferHandle, &BufferLen, &Status);
unsigned char *lpBuffer = new unsigned char[BufferLen];
C_CopyBuffer(BufferHandle, lpBuffer, BufferLen, &Status);
C_FreeBuffer(BufferHandle, &Status);
// use lpBuffer
delete[] lpBuffer;
```
Note that, for the sake of brevity, error checking has been omitted from the above code.

## See Also
- [[C_SaveWaveScatter.md]] -- save wave scatter to file
- [[C_CopyBuffer.md]] -- copy buffer contents
- [[C_FreeBuffer.md]] -- free buffer handle
- [[C_LoadWaveScatterMem.md]] -- load wave scatter from memory
