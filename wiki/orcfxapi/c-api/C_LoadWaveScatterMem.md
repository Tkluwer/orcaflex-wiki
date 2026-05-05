---
title: "C_LoadWaveScatterMem"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_LoadWaveScatterMem(TOrcFxAPIHandle WaveScatterHandle, int DataFileType, const unsigned char *lpBuffer, int64_t BufferLen, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_LoadWaveScatterMem.htm"
source_hash: "53fe447d60675e12715d4da0597e5f8410f3f793.html"
topics: [wave-scatter, load, memory, buffer]
related_functions: ["C_LoadWaveScatter.md", "C_SaveWaveScatterMem.md"]
---
# C_LoadWaveScatterMem

## Signature
```c
void C_LoadWaveScatterMem(
    TOrcFxAPIHandle WaveScatterHandle,
    int DataFileType,
    const unsigned char *lpBuffer,
    int64_t BufferLen,
    int *lpStatus
);
```

## Description
Call `C_LoadWaveScatterMem` to load OrcaFlex wave scatter data, held in memory, into a wave scatter object.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| WaveScatterHandle | TOrcFxAPIHandle | IN | The wave scatter handle returned by `C_CreateWaveScatter`. |
| DataFileType | int | IN | Must be `dftBinary`. |
| lpBuffer | const unsigned char* | IN | Pointer to the buffer. |
| BufferLen | int64_t | IN | The length of the buffer. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function does not return a value. Status is returned via lpStatus. |

## See Also
- [[C_LoadWaveScatter.md]] — load wave scatter data from file
- [[C_SaveWaveScatterMem.md]] — save wave scatter data to memory buffer
