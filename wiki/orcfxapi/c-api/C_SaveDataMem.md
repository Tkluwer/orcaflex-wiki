---
title: "C_SaveDataMem"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SaveDataMem(TOrcFxAPIHandle ModelHandle, int DataFileType, TOrcFxAPIHandle *lpBufferHandle, int64_t *lpBufferLen, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SaveDataMem.htm"
source_hash: "5c422dc279d9dcc14e0f0549f8770dd37490b2f3.html"
topics: [save, data, model, memory-output]
related_functions: ["C_SaveData.md", "C_LoadDataMem.md", "C_SaveSimulationMem.md", "C_CopyBuffer.md", "C_FreeBuffer.md"]
---
# C_SaveDataMem

## Signature
```c
void C_SaveDataMem(
    TOrcFxAPIHandle ModelHandle,
    int DataFileType,
    TOrcFxAPIHandle *lpBufferHandle,
    int64_t *lpBufferLen,
    int *lpStatus
);
```

## Description
Call `C_SaveDataMem` to save the data of an OrcaFlex model to memory.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| DataFileType | int | IN | Either `dftBinary` or `dftText`, to indicate whether to save the data in binary or text format. |
| lpBufferHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which a handle to the saved buffer will be returned. |
| lpBufferLen | int64_t* | OUT | Points to a variable in which the length of the saved buffer will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## Remarks
In order to extract the contents of the buffer, you must follow the call to `C_SaveDataMem` with calls to `C_CopyBuffer` and `C_FreeBuffer`. Use the value returned in `lpBufferLen` to allocate a suitably sized buffer. Pass this to `C_CopyBuffer` to perform the copy. Finally, call `C_FreeBuffer` to free the buffer handle.

Such code typically looks like this:
```c
TOrcFxAPIHandle BufferHandle;
int64_t BufferLen;
int Status;
C_SaveDataMem(ModelHandle, DataFileType, &BufferHandle, &BufferLen, &Status);
unsigned char *lpBuffer = new unsigned char[BufferLen];
C_CopyBuffer(BufferHandle, lpBuffer, BufferLen, &Status);
C_FreeBuffer(BufferHandle, &Status);
// use lpBuffer
delete[] lpBuffer;
```
Note that, for the sake of brevity, error checking has been omitted from the above code.

## See Also
- [[C_SaveData.md]] -- save data to file
- [[C_CopyBuffer.md]] -- copy buffer contents to caller memory
- [[C_FreeBuffer.md]] -- free the buffer handle
- [[C_LoadDataMem.md]] -- load data from memory
- [[C_LoadSimulationMem.md]] -- load simulation from memory
- [[C_SaveSimulationMem.md]] -- save simulation to memory
