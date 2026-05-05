---
title: "C_LoadData"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_LoadData(TOrcFxAPIHandle ModelHandle, LPCTSTR lpDataFileName, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_LoadData.htm"
source_hash: "541d434f839a3d5f94e1c353dc039e452f7c0d25.html"
topics: [load, data-file, simulation-file, file-io]
related_functions: ["C_LoadDataMem.md", "C_LoadSimulation.md", "C_RunSimulation.md", "C_RunSimulation2.md", "C_SaveData.md", "C_SaveSimulation.md"]
---
# C_LoadData

## Signature
```c
void C_LoadData(
    TOrcFxAPIHandle ModelHandle,
    LPCTSTR lpDataFileName,
    int *lpStatus
);
```

## Description
Call `C_LoadData` to load an OrcaFlex data file into a model. The following file types are supported:

1. OrcaFlex data file in binary or text format
2. OrcaFlex simulation file (only the data part of the file is loaded)
3. OrcaWave results file

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpDataFileName | LPCTSTR | IN | Points to a null-terminated string containing the name of the data file to load. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function does not return a value. Status is returned via lpStatus. |

## Notes
- **Unicode**: The Unicode function name is `C_LoadDataW` and the ANSI function name is `C_LoadDataA`.

## See Also
- [[C_LoadDataMem.md]] — load data from memory buffer
- [[C_LoadSimulation.md]] — load a pre-run simulation file
- [[C_RunSimulation.md]] — run a simulation
- [[C_RunSimulation2.md]] — run a simulation with auto-save
- [[C_SaveData.md]] — save model data to file
- [[C_SaveSimulation.md]] — save simulation results to file
