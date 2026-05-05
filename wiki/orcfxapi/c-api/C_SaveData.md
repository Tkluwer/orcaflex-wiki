---
title: "C_SaveData"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SaveData(TOrcFxAPIHandle ModelHandle, LPCTSTR lpDataFileName, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SaveData.htm"
source_hash: "8f7a22b51bc7a73e0ae3302e169cb95de253135a.html"
topics: [save, data, model, file-output]
related_functions: ["C_SaveDataMem.md", "C_LoadData.md", "C_SaveSimulation.md", "C_RunSimulation.md", "C_RunSimulation2.md"]
---
# C_SaveData

## Signature
```c
void C_SaveData(
    TOrcFxAPIHandle ModelHandle,
    LPCTSTR lpDataFileName,
    int *lpStatus
);
```

## Description
Call `C_SaveData` to save the data of an OrcaFlex model to file. Binary or text data files can be saved.

If the file extension is `.yml` then a text data file will be saved; otherwise a binary data file will be saved.

**Unicode/ANSI**: The Unicode function name is `C_SaveDataW` and the ANSI function name is `C_SaveDataA`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpDataFileName | LPCTSTR | IN | Points to a null-terminated string containing the name of the file to be saved. If the file extension is `.yml` then a text data file will be saved; otherwise a binary data file will be saved. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[C_LoadData.md]] -- load data from file
- [[C_LoadSimulation.md]] -- load a simulation from file
- [[C_SaveDataMem.md]] -- save data to memory
- [[C_SaveSimulation.md]] -- save simulation file
- [[C_RunSimulation.md]] -- run a simulation
- [[C_RunSimulation2.md]] -- run a simulation (with auto-save support)
