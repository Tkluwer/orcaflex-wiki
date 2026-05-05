---
title: "C_LoadSimulationMem"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_LoadSimulationMem(TOrcFxAPIHandle ModelHandle, const unsigned char *lpBuffer, int64_t BufferLen, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_LoadSimulationMem.htm"
source_hash: "99680e4ca8272f424e3d12e06ea0bc4dfa1e8ada.html"
topics: [load, simulation, memory, buffer]
related_functions: ["C_LoadDataMem.md", "C_LoadSimulation.md", "C_SaveDataMem.md", "C_SaveSimulationMem.md"]
---
# C_LoadSimulationMem

## Signature
```c
void C_LoadSimulationMem(
    TOrcFxAPIHandle ModelHandle,
    const unsigned char *lpBuffer,
    int64_t BufferLen,
    int *lpStatus
);
```

## Description
Call `C_LoadSimulationMem` to load a pre-run OrcaFlex simulation, held in memory, into a model.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpBuffer | const unsigned char* | IN | Pointer to the buffer. |
| BufferLen | int64_t | IN | The length of the buffer. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function does not return a value. Status is returned via lpStatus. |

## See Also
- [[C_LoadDataMem.md]] — load data from memory buffer
- [[C_LoadSimulation.md]] — load simulation from file
- [[C_SaveDataMem.md]] — save data to memory buffer
- [[C_SaveSimulationMem.md]] — save simulation to memory buffer
