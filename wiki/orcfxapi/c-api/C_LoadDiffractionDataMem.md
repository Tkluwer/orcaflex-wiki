---
title: "C_LoadDiffractionDataMem"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_LoadDiffractionDataMem(TOrcFxAPIHandle DiffractionHandle, int DataFileType, const unsigned char *lpBuffer, int64_t BufferLen, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_LoadDiffractionDataMem.htm"
source_hash: "fb6c8aaa35268b1dea4659ad1177d4fa9ac6cabc.html"
topics: [diffraction, load, memory, buffer, orcawave]
related_functions: ["C_LoadDiffractionData.md", "C_LoadDiffractionResults.md", "C_LoadDiffractionResultsMem.md", "C_SaveDiffractionData.md", "C_SaveDiffractionDataMem.md", "C_SaveDiffractionResults.md", "C_SaveDiffractionResultsMem.md"]
---
# C_LoadDiffractionDataMem

## Signature
```c
void C_LoadDiffractionDataMem(
    TOrcFxAPIHandle DiffractionHandle,
    int DataFileType,
    const unsigned char *lpBuffer,
    int64_t BufferLen,
    int *lpStatus
);
```

## Description
Call `C_LoadDiffractionDataMem` to load diffraction data, held in memory, into a diffraction object.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| DiffractionHandle | TOrcFxAPIHandle | IN | The diffraction handle returned by `C_CreateDiffraction`. |
| DataFileType | int | IN | Either `dftBinary` or `dftText`, to indicate whether the buffer contains data in binary or text format. |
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
- [[C_LoadDiffractionResultsMem.md]] — load diffraction results from memory buffer
- [[C_SaveDiffractionData.md]] — save diffraction data to file
- [[C_SaveDiffractionDataMem.md]] — save diffraction data to memory buffer
- [[C_SaveDiffractionResults.md]] — save diffraction results to file
- [[C_SaveDiffractionResultsMem.md]] — save diffraction results to memory buffer
