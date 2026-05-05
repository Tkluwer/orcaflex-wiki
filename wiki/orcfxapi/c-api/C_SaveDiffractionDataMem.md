---
title: "C_SaveDiffractionDataMem"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SaveDiffractionDataMem(TOrcFxAPIHandle DiffractionHandle, int DataFileType, TOrcFxAPIHandle *lpBufferHandle, int64_t *lpBufferLen, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SaveDiffractionDataMem.htm"
source_hash: "de5b3d31d1f3a4d8ab3c511e50c7e61d9b844d8a.html"
topics: [save, diffraction, data, memory-output, orcawave]
related_functions: ["C_SaveDiffractionData.md", "C_LoadDiffractionDataMem.md", "C_SaveDiffractionResultsMem.md", "C_CopyBuffer.md", "C_FreeBuffer.md"]
---
# C_SaveDiffractionDataMem

## Signature
```c
void C_SaveDiffractionDataMem(
    TOrcFxAPIHandle DiffractionHandle,
    int DataFileType,
    TOrcFxAPIHandle *lpBufferHandle,
    int64_t *lpBufferLen,
    int *lpStatus
);
```

## Description
Call `C_SaveDiffractionDataMem` to save OrcaWave data to memory.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| DiffractionHandle | TOrcFxAPIHandle | IN | The diffraction handle returned by `C_CreateDiffraction`. |
| DataFileType | int | IN | Either `dftBinary` or `dftText`, to indicate whether to save the data in binary or text format. |
| lpBufferHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which a handle to the saved buffer will be returned. |
| lpBufferLen | int64_t* | OUT | Points to a variable in which the length of the saved buffer will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## Remarks
In order to extract the contents of the buffer, you must follow the call to `C_SaveDiffractionDataMem` with calls to `C_CopyBuffer` and `C_FreeBuffer`. Use the value returned in `lpBufferLen` to allocate a suitably sized buffer. Pass this to `C_CopyBuffer` to perform the copy. Finally, call `C_FreeBuffer` to free the buffer handle.

Such code typically looks like this:
```c
TOrcFxAPIHandle BufferHandle;
int64_t BufferLen;
int Status;
C_SaveDiffractionDataMem(DiffractionHandle, DataFileType, &BufferHandle, &BufferLen, &Status);
unsigned char *lpBuffer = new unsigned char[BufferLen];
C_CopyBuffer(BufferHandle, lpBuffer, BufferLen, &Status);
C_FreeBuffer(BufferHandle, &Status);
// use lpBuffer
delete[] lpBuffer;
```
Note that, for the sake of brevity, error checking has been omitted from the above code.

## See Also
- [[C_SaveDiffractionData.md]] -- save diffraction data to file
- [[C_LoadDiffractionData.md]] -- load diffraction data from file
- [[C_LoadDiffractionDataMem.md]] -- load diffraction data from memory
- [[C_LoadDiffractionResults.md]] -- load diffraction results from file
- [[C_LoadDiffractionResultsMem.md]] -- load diffraction results from memory
- [[C_SaveDiffractionResults.md]] -- save diffraction results to file
- [[C_SaveDiffractionResultsMem.md]] -- save diffraction results to memory
- [[C_CopyBuffer.md]] -- copy buffer contents
- [[C_FreeBuffer.md]] -- free buffer handle
