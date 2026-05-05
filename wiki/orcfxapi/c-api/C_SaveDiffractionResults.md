---
title: "C_SaveDiffractionResults"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SaveDiffractionResults(TOrcFxAPIHandle DiffractionHandle, LPCSTR lpFileName, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SaveDiffractionResults.htm"
source_hash: "09f871cf1752ed65abf23e39ea4be0ee1420e009.html"
topics: [save, diffraction, results, file-output, orcawave]
related_functions: ["C_SaveDiffractionResultsMem.md", "C_LoadDiffractionResults.md", "C_SaveDiffractionData.md", "C_LoadDiffractionData.md"]
---
# C_SaveDiffractionResults

## Signature
```c
void C_SaveDiffractionResults(
    TOrcFxAPIHandle DiffractionHandle,
    LPCSTR lpFileName,
    int *lpStatus
);
```

## Description
Call `C_SaveDiffractionResults` to save OrcaWave results to file.

**Unicode/ANSI**: The Unicode function name is `C_SaveDiffractionResultsW` and the ANSI function name is `C_SaveDiffractionResultsA`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| DiffractionHandle | TOrcFxAPIHandle | IN | The diffraction handle returned by `C_CreateDiffraction`. |
| lpFileName | LPCSTR | IN | Points to a null-terminated string containing the name of the diffraction results file. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[C_LoadDiffractionData.md]] -- load diffraction data
- [[C_LoadDiffractionDataMem.md]] -- load diffraction data from memory
- [[C_LoadDiffractionResults.md]] -- load diffraction results
- [[C_LoadDiffractionResultsMem.md]] -- load diffraction results from memory
- [[C_SaveDiffractionData.md]] -- save diffraction data
- [[C_SaveDiffractionDataMem.md]] -- save diffraction data to memory
- [[C_SaveDiffractionResultsMem.md]] -- save diffraction results to memory
