---
title: "C_SaveSimulationMem"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SaveSimulationMem(TOrcFxAPIHandle ModelHandle, TOrcFxAPIHandle *lpBufferHandle, int64_t *lpBufferLen, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SaveSimulationMem.htm"
source_hash: "c12d024788314fddb821afeb3f807752cbf92f4d.html"
topics: [save, simulation, memory-output]
related_functions: ["C_SaveSimulation.md", "C_SaveDataMem.md", "C_LoadSimulationMem.md", "C_CopyBuffer.md", "C_FreeBuffer.md"]
---
# C_SaveSimulationMem

## Signature
```c
void C_SaveSimulationMem(
    TOrcFxAPIHandle ModelHandle,
    TOrcFxAPIHandle *lpBufferHandle,
    int64_t *lpBufferLen,
    int *lpStatus
);
```

## Description
Call `C_SaveSimulationMem` to save an OrcaFlex simulation to memory.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpBufferHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which a handle to the saved buffer will be returned. |
| lpBufferLen | int64_t* | OUT | Points to a variable in which the length of the saved buffer will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## Remarks
In order to extract the contents of the buffer, you must follow the call to `C_SaveSimulationMem` with calls to `C_CopyBuffer` and `C_FreeBuffer`. Use the value returned in `lpBufferLen` to allocate a suitably sized buffer. Pass this to `C_CopyBuffer` to perform the copy. Finally, call `C_FreeBuffer` to free the buffer handle.

Such code typically looks like this:
```c
TOrcFxAPIHandle BufferHandle;
int64_t BufferLen;
int Status;
C_SaveSimulationMem(ModelHandle, &BufferHandle, &BufferLen, &Status);
unsigned char *lpBuffer = new unsigned char[BufferLen];
C_CopyBuffer(BufferHandle, lpBuffer, BufferLen, &Status);
C_FreeBuffer(BufferHandle, &Status);
// use lpBuffer
delete[] lpBuffer;
```
Note that, for the sake of brevity, error checking has been omitted from the above code.

## See Also
- [[C_SaveSimulation.md]] -- save simulation to file
- [[C_CopyBuffer.md]] -- copy buffer contents
- [[C_FreeBuffer.md]] -- free buffer handle
- [[C_LoadDataMem.md]] -- load data from memory
- [[C_LoadSimulationMem.md]] -- load simulation from memory
- [[C_SaveDataMem.md]] -- save model data to memory
