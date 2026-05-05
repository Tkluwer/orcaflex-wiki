---
title: "C_FreeBuffer"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_FreeBuffer(TOrcFxAPIHandle SourceBufferHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_FreeBuffer.htm"
source_hash: "8befa6442c6775b6f2a6ea209ff9104ff63be53b.html"
topics: ["general", "buffer", "memory"]
related_functions: ["C_CopyBuffer.md", "C_SaveDataMem.md", "C_SaveSimulationMem.md"]
---
# C_FreeBuffer

## Signature
```c
void C_FreeBuffer(
    TOrcFxAPIHandle SourceBufferHandle,
    int *lpStatus
);
```

## Description
Call `C_FreeBuffer` to free a buffer handle. For examples of how to use this function, refer to `C_SaveDataMem` and `C_SaveSimulationMem`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| SourceBufferHandle | TOrcFxAPIHandle | IN | The handle to the source buffer. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_CopyBuffer.md]] -- copies data from a buffer to memory
