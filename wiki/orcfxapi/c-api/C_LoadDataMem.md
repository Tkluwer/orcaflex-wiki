---
title: "C_LoadDataMem"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_LoadDataMem(TOrcFxAPIHandle ModelHandle, int DataFileType, const unsigned char *lpBuffer, int64_t BufferLen, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_LoadDataMem.htm"
source_hash: "b363b95948c5eb3241826d476689a0881131cffa.html"
topics: [load, data-file, memory, buffer, file-io]
related_functions: ["C_LoadData.md", "C_LoadSimulationMem.md", "C_SaveDataMem.md", "C_SaveSimulationMem.md"]
---
# C_LoadDataMem

## Signature
```c
void C_LoadDataMem(
    TOrcFxAPIHandle ModelHandle,
    int DataFileType,
    const unsigned char *lpBuffer,
    int64_t BufferLen,
    int *lpStatus
);
```

## Description
Call `C_LoadDataMem` to load OrcaFlex data, held in memory, into a model.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| DataFileType | int | IN | Either `dftBinary` or `dftText`, to indicate whether the buffer contains data in binary or text format. |
| lpBuffer | const unsigned char* | IN | Pointer to the buffer. |
| BufferLen | int64_t | IN | The length of the buffer. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function does not return a value. Status is returned via lpStatus. |

## See Also
- [[C_LoadData.md]] — load data from file
- [[C_LoadSimulationMem.md]] — load simulation from memory buffer
- [[C_SaveDataMem.md]] — save data to memory buffer
- [[C_SaveSimulationMem.md]] — save simulation to memory buffer
