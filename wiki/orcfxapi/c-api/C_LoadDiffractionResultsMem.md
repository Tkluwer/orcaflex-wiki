---
title: "C_LoadDiffractionResultsMem"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_LoadDiffractionResultsMem(TOrcFxAPIHandle DiffractionHandle, const unsigned char *lpBuffer, int64_t BufferLen, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_LoadDiffractionResultsMem.htm"
source_hash: "fe1d2ab0897df6af15acd71927af4ae33cb50eb5.html"
topics: [diffraction, load, results, memory, buffer, orcawave]
related_functions: ["C_LoadDiffractionData.md", "C_LoadDiffractionResults.md", "C_SaveDiffractionData.md", "C_SaveDiffractionDataMem.md", "C_SaveDiffractionResults.md", "C_SaveDiffractionResultsMem.md"]
---
# C_LoadDiffractionResultsMem

## Signature
```c
void C_LoadDiffractionResultsMem(
    TOrcFxAPIHandle DiffractionHandle,
    const unsigned char *lpBuffer,
    int64_t BufferLen,
    int *lpStatus
);
```

## Description
Call `C_LoadDiffractionResultsMem` to load diffraction results, held in memory, into a diffraction object.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| DiffractionHandle | TOrcFxAPIHandle | IN | The diffraction handle returned by `C_CreateDiffraction`. |
| lpBuffer | const unsigned char* | IN | Pointer to the buffer. |
| BufferLen | int64_t | IN | The length of the buffer. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function does not return a value. Status is returned via lpStatus. |

## See Also
- [[C_LoadDiffractionData.md]] — load diffraction data from file
- [[C_LoadDiffractionResults.md]] — load diffraction results from file
- [[C_SaveDiffractionData.md]] — save diffraction data to file
- [[C_SaveDiffractionDataMem.md]] — save diffraction data to memory buffer
- [[C_SaveDiffractionResults.md]] — save diffraction results to file
- [[C_SaveDiffractionResultsMem.md]] — save diffraction results to memory buffer
