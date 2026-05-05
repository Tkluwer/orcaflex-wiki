---
title: "C_CalculateFatigue"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_CalculateFatigue(TOrcFxAPIHandle FatigueHandle, LPCSTR lpResultsFileName, TStringProgressHandlerProc FatigueProgressHandlerProc, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_CalculateFatigue.htm"
source_hash: "bfdb017c65e3693f53fadcdadb3d5371c487a4ee.html"
topics: ["fatigue", "calculation"]
related_functions: ["C_CreateFatigue.md", "C_GetFatigueOutput.md", "C_LoadFatigue.md", "C_SaveFatigue.md", "C_DestroyFatigue.md"]
---
# C_CalculateFatigue

## Signature
```c
void C_CalculateFatigue(
    TOrcFxAPIHandle FatigueHandle,
    LPCSTR lpResultsFileName,
    TStringProgressHandlerProc FatigueProgressHandlerProc,
    int *lpStatus
);
```

## Description
`C_CalculateFatigue` is called to perform a fatigue calculation after creating and populating a fatigue object, or loading an existing fatigue file with `C_LoadFatigue`.

The results of the calculation can be optionally saved to a results file. This file can be an Excel spreadsheet (`.xlsx` or `.xls`), a comma separated text file (`.csv`) or a tab delimited text file (`.txt`).

After the calculation is complete, the results can be obtained by calling `C_GetFatigueOutput`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| FatigueHandle | TOrcFxAPIHandle | IN | The fatigue analysis handle returned by `C_CreateFatigue`. |
| lpResultsFileName | LPCSTR | IN | Points to a null-terminated string containing the name of the results file. The file can be a text file (`.txt`), an Excel spreadsheet (`.xlsx` or `.xls`) or a comma separated text file (`.csv`). The decision is taken based on the file extension that you specify. `NULL` can be passed if no results file is required. |
| FatigueProgressHandlerProc | TStringProgressHandlerProc | IN | A callback function to handle notifications of the progress of the fatigue calculation. If you do not want to receive such notifications, pass `NULL`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## Notes
The Unicode function name is `C_CalculateFatigueW` and the ANSI function name is `C_CalculateFatigueA`.

## See Also
- [[C_CreateFatigue.md]] -- creates a fatigue analysis object
- [[C_GetFatigueOutput.md]] -- retrieves fatigue calculation output
- [[C_LoadFatigue.md]] -- loads an existing fatigue file
- [[C_SaveFatigue.md]] -- saves a fatigue file
- [[C_DestroyFatigue.md]] -- destroys a fatigue object
