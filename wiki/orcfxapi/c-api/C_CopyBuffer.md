---
title: "C_CopyBuffer"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_CopyBuffer(TOrcFxAPIHandle SourceBufferHandle, unsigned char *lpDestBuffer, int64_t DestBufferLen, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_CopyBuffer.htm"
source_hash: "82769e86dabb82996a2b9265e68fb973be9b30ce.html"
topics: ["general", "buffer", "memory"]
related_functions: ["C_FreeBuffer.md", "C_SaveDataMem.md", "C_SaveSimulationMem.md"]
---
# C_CopyBuffer

## Signature
```c
void C_CopyBuffer(
    TOrcFxAPIHandle SourceBufferHandle,
    unsigned char *lpDestBuffer,
    int64_t DestBufferLen,
    int *lpStatus
);
```

## Description
Call `C_CopyBuffer` to copy from a buffer handle to a block of memory. For examples of how to use this function, refer to `C_SaveDataMem` and `C_SaveSimulationMem`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| SourceBufferHandle | TOrcFxAPIHandle | IN | The handle to the source buffer. |
| lpDestBuffer | unsigned char* | OUT | Pointer to the destination buffer. |
| DestBufferLen | int64_t | IN | The length of the destination buffer. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_FreeBuffer.md]] -- frees a buffer handle
