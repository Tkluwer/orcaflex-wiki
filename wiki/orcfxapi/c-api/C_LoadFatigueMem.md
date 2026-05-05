---
title: "C_LoadFatigueMem"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_LoadFatigueMem(TOrcFxAPIHandle FatigueHandle, int DataFileType, const unsigned char *lpBuffer, int64_t BufferLen, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_LoadFatigueMem.htm"
source_hash: "ad96501d918e82b905e035c323ed61c0a837558f.html"
topics: [fatigue, load, memory, buffer]
related_functions: ["C_LoadFatigue.md", "C_SaveFatigueMem.md"]
---
# C_LoadFatigueMem

## Signature
```c
void C_LoadFatigueMem(
    TOrcFxAPIHandle FatigueHandle,
    int DataFileType,
    const unsigned char *lpBuffer,
    int64_t BufferLen,
    int *lpStatus
);
```

## Description
Call `C_LoadFatigueMem` to load OrcaFlex fatigue data, held in memory, into a fatigue object.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| FatigueHandle | TOrcFxAPIHandle | IN | The fatigue analysis handle returned by `C_CreateFatigue`. |
| DataFileType | int | IN | Either `dftBinary` or `dftText`, to indicate whether the buffer contains data in binary or text format. |
| lpBuffer | const unsigned char* | IN | Pointer to the buffer. |
| BufferLen | int64_t | IN | The length of the buffer. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function does not return a value. Status is returned via lpStatus. |

## See Also
- [[C_LoadFatigue.md]] — load fatigue analysis from file
- [[C_SaveFatigueMem.md]] — save fatigue analysis to memory buffer
