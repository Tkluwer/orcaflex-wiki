---
title: "C_SaveFatigue"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SaveFatigue(TOrcFxAPIHandle FatigueHandle, LPCSTR lpFileName, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SaveFatigue.htm"
source_hash: "7b2f6c337fb88a496add89c37f797607805eb9c2.html"
topics: [save, fatigue, analysis, file-output]
related_functions: ["C_SaveFatigueMem.md", "C_CreateFatigue.md", "C_CalculateFatigue.md", "C_LoadFatigue.md"]
---
# C_SaveFatigue

## Signature
```c
void C_SaveFatigue(
    TOrcFxAPIHandle FatigueHandle,
    LPCSTR lpFileName,
    int *lpStatus
);
```

## Description
`C_SaveFatigue` is called to save a fatigue analysis to an OrcaFlex fatigue file.

**Unicode/ANSI**: The Unicode function name is `C_SaveFatigueW` and the ANSI function name is `C_SaveFatigueA`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| FatigueHandle | TOrcFxAPIHandle | IN | The fatigue analysis handle returned by `C_CreateFatigue`. |
| lpFileName | LPCSTR | IN | Points to a null-terminated string containing the name of the file to be saved. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[C_CreateFatigue.md]] -- create a fatigue analysis
- [[C_CalculateFatigue.md]] -- run the fatigue calculation
- [[C_LoadFatigue.md]] -- load a fatigue file
- [[C_SaveFatigueMem.md]] -- save fatigue to memory
- [[C_DestroyFatigue.md]] -- destroy a fatigue analysis
