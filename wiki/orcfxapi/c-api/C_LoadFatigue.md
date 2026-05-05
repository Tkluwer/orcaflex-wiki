---
title: "C_LoadFatigue"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_LoadFatigue(TOrcFxAPIHandle FatigueHandle, LPCSTR lpFileName, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_LoadFatigue.htm"
source_hash: "731dbdf43e0788a6ae9c711a4457031bc8f86c21.html"
topics: [fatigue, load, file-io]
related_functions: ["C_CreateFatigue.md", "C_CalculateFatigue.md", "C_LoadFatigueMem.md", "C_SaveFatigue.md", "C_DestroyFatigue.md"]
---
# C_LoadFatigue

## Signature
```c
void C_LoadFatigue(
    TOrcFxAPIHandle FatigueHandle,
    LPCSTR lpFileName,
    int *lpStatus
);
```

## Description
`C_LoadFatigue` is used to load an OrcaFlex fatigue file into a fatigue object.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| FatigueHandle | TOrcFxAPIHandle | IN | The fatigue analysis handle returned by `C_CreateFatigue`. |
| lpFileName | LPCSTR | IN | Points to a null-terminated string containing the name of the fatigue file to load. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function does not return a value. Status is returned via lpStatus. |

## Notes
- **Unicode**: The Unicode function name is `C_LoadFatigueW` and the ANSI function name is `C_LoadFatigueA`.

## See Also
- [[C_CreateFatigue.md]] — create a fatigue analysis object
- [[C_CalculateFatigue.md]] — run the fatigue calculation
- [[C_LoadFatigueMem.md]] — load fatigue data from memory buffer
- [[C_SaveFatigue.md]] — save fatigue analysis to file
- [[C_DestroyFatigue.md]] — destroy a fatigue analysis object
