---
title: "C_SaveDiffractionResultsMem"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SaveDiffractionResultsMem(TOrcFxAPIHandle DiffractionHandle, TOrcFxAPIHandle *lpBufferHandle, int64_t *lpBufferLen, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SaveDiffractionResultsMem.htm"
source_hash: "e8860be61fab2b278ab83f954b470d92fa571466.html"
topics: [save, diffraction, results, memory-output, orcawave]
related_functions: ["C_SaveDiffractionResults.md", "C_LoadDiffractionResultsMem.md", "C_SaveDiffractionDataMem.md", "C_CopyBuffer.md", "C_FreeBuffer.md"]
---
# C_SaveDiffractionResultsMem

## Signature
```c
void C_SaveDiffractionResultsMem(
    TOrcFxAPIHandle DiffractionHandle,
    TOrcFxAPIHandle *lpBufferHandle,
    int64_t *lpBufferLen,
    int *lpStatus
);
```

## Description
Call `C_SaveDiffractionResultsMem` to save OrcaWave results to memory.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| DiffractionHandle | TOrcFxAPIHandle | IN | The diffraction handle returned by `C_CreateDiffraction`. |
| lpBufferHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which a handle to the saved buffer will be returned. |
| lpBufferLen | int64_t* | OUT | Points to a variable in which the length of the saved buffer will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## Remarks
In order to extract the contents of the buffer, you must follow the call to `C_SaveDiffractionResultsMem` with calls to `C_CopyBuffer` and `C_FreeBuffer`. Use the value returned in `lpBufferLen` to allocate a suitably sized buffer. Pass this to `C_CopyBuffer` to perform the copy. Finally, call `C_FreeBuffer` to free the buffer handle.

Such code typically looks like this:
```c
TOrcFxAPIHandle BufferHandle;
int64_t BufferLen;
int Status;
C_SaveDiffractionResultsMem(DiffractionHandle, &BufferHandle, &BufferLen, &Status);
unsigned char *lpBuffer = new unsigned char[BufferLen];
C_CopyBuffer(BufferHandle, lpBuffer, BufferLen, &Status);
C_FreeBuffer(BufferHandle, &Status);
// use lpBuffer
delete[] lpBuffer;
```
Note that, for the sake of brevity, error checking has been omitted from the above code.

## See Also
- [[C_SaveDiffractionResults.md]] -- save diffraction results to file
- [[C_LoadDiffractionData.md]] -- load diffraction data
- [[C_LoadDiffractionDataMem.md]] -- load diffraction data from memory
- [[C_LoadDiffractionResults.md]] -- load diffraction results
- [[C_LoadDiffractionResultsMem.md]] -- load diffraction results from memory
- [[C_SaveDiffractionData.md]] -- save diffraction data
- [[C_SaveDiffractionDataMem.md]] -- save diffraction data to memory
- [[C_CopyBuffer.md]] -- copy buffer contents
- [[C_FreeBuffer.md]] -- free buffer handle
