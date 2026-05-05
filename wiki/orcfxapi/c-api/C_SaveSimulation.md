---
title: "C_SaveSimulation"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SaveSimulation(TOrcFxAPIHandle ModelHandle, LPCTSTR lpSimFileName, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SaveSimulation.htm"
source_hash: "3e9bdcc58acb458197b6aa1b677935d530d251e1.html"
topics: [save, simulation, file-output]
related_functions: ["C_SaveSimulationMem.md", "C_SaveData.md", "C_LoadSimulation.md", "C_RunSimulation.md", "C_RunSimulation2.md"]
---
# C_SaveSimulation

## Signature
```c
void C_SaveSimulation(
    TOrcFxAPIHandle ModelHandle,
    LPCTSTR lpSimFileName,
    int *lpStatus
);
```

## Description
Call `C_SaveSimulation` to save an OrcaFlex simulation file.

**Unicode/ANSI**: The Unicode function name is `C_SaveSimulationW` and the ANSI function name is `C_SaveSimulationA`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpSimFileName | LPCTSTR | IN | Points to a null-terminated string containing the name of the file to be saved. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[C_SaveSimulationMem.md]] -- save simulation to memory
- [[C_LoadData.md]] -- load data from file
- [[C_LoadSimulation.md]] -- load a simulation from file
- [[C_RunSimulation.md]] -- run a simulation
- [[C_RunSimulation2.md]] -- run a simulation (with auto-save)
- [[C_SaveData.md]] -- save model data
