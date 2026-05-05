---
title: "C_LoadSimulation"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_LoadSimulation(TOrcFxAPIHandle ModelHandle, LPCTSTR lpSimFileName, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_LoadSimulation.htm"
source_hash: "c1796399e4df71026e44e0f83dc47cd66ef45d14.html"
topics: [load, simulation, file-io]
related_functions: ["C_LoadData.md", "C_LoadSimulationMem.md", "C_RunSimulation.md", "C_RunSimulation2.md", "C_SaveData.md", "C_SaveSimulation.md"]
---
# C_LoadSimulation

## Signature
```c
void C_LoadSimulation(
    TOrcFxAPIHandle ModelHandle,
    LPCTSTR lpSimFileName,
    int *lpStatus
);
```

## Description
Call `C_LoadSimulation` to load a pre-run OrcaFlex simulation into a model.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpSimFileName | LPCTSTR | IN | Points to a null-terminated string containing the name of the simulation file to load. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function does not return a value. Status is returned via lpStatus. |

## Notes
- **Unicode**: The Unicode function name is `C_LoadSimulationW` and the ANSI function name is `C_LoadSimulationA`.

## See Also
- [[C_LoadData.md]] — load data file into model
- [[C_LoadSimulationMem.md]] — load simulation from memory buffer
- [[C_RunSimulation.md]] — run a simulation
- [[C_RunSimulation2.md]] — run a simulation with auto-save
- [[C_SaveData.md]] — save model data to file
- [[C_SaveSimulation.md]] — save simulation results to file
