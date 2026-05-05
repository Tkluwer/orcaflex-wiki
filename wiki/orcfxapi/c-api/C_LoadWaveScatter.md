---
title: "C_LoadWaveScatter"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_LoadWaveScatter(TOrcFxAPIHandle WaveScatterHandle, LPCSTR lpFileName, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_LoadWaveScatter.htm"
source_hash: "eca4c177e9270f9dad45b108406c7ab02ca82d0a.html"
topics: [wave-scatter, load, file-io]
related_functions: ["C_CreateWaveScatter.md", "C_SaveWaveScatter.md", "C_DestroyWaveScatter.md"]
---
# C_LoadWaveScatter

## Signature
```c
void C_LoadWaveScatter(
    TOrcFxAPIHandle WaveScatterHandle,
    LPCSTR lpFileName,
    int *lpStatus
);
```

## Description
`C_LoadWaveScatter` is used to load an OrcaFlex wave scatter data file into a wave scatter object.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| WaveScatterHandle | TOrcFxAPIHandle | IN | The wave scatter handle returned by `C_CreateWaveScatter`. |
| lpFileName | LPCSTR | IN | Points to a null-terminated string containing the name of the wave scatter data file to load. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function does not return a value. Status is returned via lpStatus. |

## Notes
- **Unicode**: The Unicode function name is `C_LoadWaveScatterW` and the ANSI function name is `C_LoadWaveScatterA`.

## See Also
- [[C_CreateWaveScatter.md]] — create a wave scatter object
- [[C_SaveWaveScatter.md]] — save wave scatter data to file
- [[C_DestroyWaveScatter.md]] — destroy a wave scatter object
