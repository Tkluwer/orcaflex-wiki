---
title: "C_LoadDiffractionResults"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_LoadDiffractionResults(TOrcFxAPIHandle DiffractionHandle, LPCSTR lpFileName, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_LoadDiffractionResults.htm"
source_hash: "df7ed9a47ce67a37801c1ad4edecb0a149427fff.html"
topics: [diffraction, load, results, orcawave, file-io]
related_functions: ["C_LoadDiffractionData.md", "C_LoadDiffractionDataMem.md", "C_LoadDiffractionResultsMem.md", "C_SaveDiffractionData.md", "C_SaveDiffractionDataMem.md", "C_SaveDiffractionResults.md", "C_SaveDiffractionResultsMem.md"]
---
# C_LoadDiffractionResults

## Signature
```c
void C_LoadDiffractionResults(
    TOrcFxAPIHandle DiffractionHandle,
    LPCSTR lpFileName,
    int *lpStatus
);
```

## Description
`C_LoadDiffractionResults` is used to load an OrcaWave results file into a diffraction object.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| DiffractionHandle | TOrcFxAPIHandle | IN | The diffraction handle returned by `C_CreateDiffraction`. |
| lpFileName | LPCSTR | IN | Points to a null-terminated string containing the name of the diffraction results file. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function does not return a value. Status is returned via lpStatus. |

## Notes
- **Unicode**: The Unicode function name is `C_LoadDiffractionResultsW` and the ANSI function name is `C_LoadDiffractionResultsA`.

## See Also
- [[C_LoadDiffractionData.md]] — load diffraction data from file
- [[C_LoadDiffractionDataMem.md]] — load diffraction data from memory buffer
- [[C_LoadDiffractionResultsMem.md]] — load diffraction results from memory buffer
- [[C_SaveDiffractionData.md]] — save diffraction data to file
- [[C_SaveDiffractionDataMem.md]] — save diffraction data to memory buffer
- [[C_SaveDiffractionResults.md]] — save diffraction results to file
- [[C_SaveDiffractionResultsMem.md]] — save diffraction results to memory buffer
