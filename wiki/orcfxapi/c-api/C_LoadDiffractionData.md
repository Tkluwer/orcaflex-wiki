---
title: "C_LoadDiffractionData"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_LoadDiffractionData(TOrcFxAPIHandle DiffractionHandle, LPCSTR lpFileName, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_LoadDiffractionData.htm"
source_hash: "0813edfc33014097efb81a7bbbedfe8775cc4c7e.html"
topics: [diffraction, load, orcawave, file-io]
related_functions: ["C_LoadDiffractionDataMem.md", "C_LoadDiffractionResults.md", "C_LoadDiffractionResultsMem.md", "C_SaveDiffractionData.md", "C_SaveDiffractionDataMem.md", "C_SaveDiffractionResults.md", "C_SaveDiffractionResultsMem.md"]
---
# C_LoadDiffractionData

## Signature
```c
void C_LoadDiffractionData(
    TOrcFxAPIHandle DiffractionHandle,
    LPCSTR lpFileName,
    int *lpStatus
);
```

## Description
`C_LoadDiffractionData` is used to load an OrcaWave data file into a diffraction object. Binary or text data files can be loaded.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| DiffractionHandle | TOrcFxAPIHandle | IN | The diffraction handle returned by `C_CreateDiffraction`. |
| lpFileName | LPCSTR | IN | Points to a null-terminated string containing the name of the diffraction data file. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function does not return a value. Status is returned via lpStatus. |

## Notes
- **Unicode**: The Unicode function name is `C_LoadDiffractionDataW` and the ANSI function name is `C_LoadDiffractionDataA`.

## See Also
- [[C_LoadDiffractionDataMem.md]] — load diffraction data from memory buffer
- [[C_LoadDiffractionResults.md]] — load diffraction results from file
- [[C_LoadDiffractionResultsMem.md]] — load diffraction results from memory buffer
- [[C_SaveDiffractionData.md]] — save diffraction data to file
- [[C_SaveDiffractionDataMem.md]] — save diffraction data to memory buffer
- [[C_SaveDiffractionResults.md]] — save diffraction results to file
- [[C_SaveDiffractionResultsMem.md]] — save diffraction results to memory buffer
