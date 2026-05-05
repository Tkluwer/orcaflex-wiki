---
title: "C_SaveWaveScatter"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SaveWaveScatter(TOrcFxAPIHandle WaveScatterHandle, LPCSTR lpFileName, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SaveWaveScatter.htm"
source_hash: "caca3ec25b0ca43ee7b43d298a9a6ec76b9a5fff.html"
topics: [save, wave-scatter, file-output]
related_functions: ["C_SaveWaveScatterMem.md", "C_CreateWaveScatter.md", "C_LoadWaveScatter.md", "C_DestroyWaveScatter.md"]
---
# C_SaveWaveScatter

## Signature
```c
void C_SaveWaveScatter(
    TOrcFxAPIHandle WaveScatterHandle,
    LPCSTR lpFileName,
    int *lpStatus
);
```

## Description
`C_SaveWaveScatter` is called to save a wave scatter object to an OrcaFlex wave scatter data file.

**Unicode/ANSI**: The Unicode function name is `C_SaveWaveScatterW` and the ANSI function name is `C_SaveWaveScatterA`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| WaveScatterHandle | TOrcFxAPIHandle | IN | The wave scatter handle returned by `C_CreateWaveScatter`. |
| lpFileName | LPCSTR | IN | Points to a null-terminated string containing the name of the file to be saved. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[C_CreateWaveScatter.md]] -- create a wave scatter object
- [[C_LoadWaveScatter.md]] -- load wave scatter data
- [[C_DestroyWaveScatter.md]] -- destroy a wave scatter object
- [[C_SaveWaveScatterMem.md]] -- save wave scatter to memory
