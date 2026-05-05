---
title: "C_SaveDiffractionData"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SaveDiffractionData(TOrcFxAPIHandle DiffractionHandle, LPCSTR lpFileName, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SaveDiffractionData.htm"
source_hash: "459a65a445ef0e4cdf802ebd96a097bfe380f4e0.html"
topics: [save, diffraction, data, file-output, orcawave]
related_functions: ["C_SaveDiffractionDataMem.md", "C_LoadDiffractionData.md", "C_SaveDiffractionResults.md", "C_LoadDiffractionResults.md"]
---
# C_SaveDiffractionData

## Signature
```c
void C_SaveDiffractionData(
    TOrcFxAPIHandle DiffractionHandle,
    LPCSTR lpFileName,
    int *lpStatus
);
```

## Description
Call `C_SaveDiffractionData` to save OrcaWave data to file. Binary or text data files can be saved.

**Unicode/ANSI**: The Unicode function name is `C_SaveDiffractionDataW` and the ANSI function name is `C_SaveDiffractionDataA`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| DiffractionHandle | TOrcFxAPIHandle | IN | The diffraction handle returned by `C_CreateDiffraction`. |
| lpFileName | LPCSTR | IN | Points to a null-terminated string containing the name of the diffraction data file. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[C_LoadDiffractionData.md]] -- load diffraction data from file
- [[C_LoadDiffractionDataMem.md]] -- load diffraction data from memory
- [[C_LoadDiffractionResults.md]] -- load diffraction results from file
- [[C_LoadDiffractionResultsMem.md]] -- load diffraction results from memory
- [[C_SaveDiffractionDataMem.md]] -- save diffraction data to memory
- [[C_SaveDiffractionResults.md]] -- save diffraction results to file
- [[C_SaveDiffractionResultsMem.md]] -- save diffraction results to memory
