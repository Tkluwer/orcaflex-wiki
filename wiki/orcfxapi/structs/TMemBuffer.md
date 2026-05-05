---
title: "TMemBuffer"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TMemBuffer.htm"
source_hash: "5ab41f6abb2aebf2480d4e1b06f6f2cfdad1fde0.html"
topics: ["struct", "memory", "buffer"]
related_functions: ["../c-api/C_CopyBuffer.md", "../c-api/C_FreeBuffer.md", "../c-api/C_GetModelProperty.md"]
---
# TMemBuffer

## Purpose
The `TMemBuffer` structure represents a memory buffer.

## Members
| Name | Type | Description |
|------|------|-------------|
| Handle | TOrcFxAPIHandle | The handle to the buffer. This would be passed as the `SourceBufferHandle` argument when calling `C_CopyBuffer` and `C_FreeBuffer`. |
| Len | int64_t | The size of the buffer in bytes. This would be passed as the `DestBufferLen` argument when calling `C_CopyBuffer`. |

## Used By
- [[../c-api/C_CopyBuffer.md|C_CopyBuffer]]
- [[../c-api/C_FreeBuffer.md|C_FreeBuffer]]
- [[../c-api/C_GetModelProperty.md|C_GetModelProperty]]

## Notes
- The buffer handle and length correspond directly to the arguments of `C_CopyBuffer` (`SourceBufferHandle` and `DestBufferLen`).
- Buffers are managed through the handle-based API; use `C_FreeBuffer` to release memory.
