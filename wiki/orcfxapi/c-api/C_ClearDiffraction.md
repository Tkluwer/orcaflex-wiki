---
title: "C_ClearDiffraction"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_ClearDiffraction(TOrcFxAPIHandle DiffractionHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_ClearDiffraction.htm"
source_hash: "93e6dee0f14a8783876e54b0665472aa5a40275a.html"
topics: ["diffraction", "clear", "reset"]
related_functions: ["C_CreateDiffraction.md"]
---
# C_ClearDiffraction

## Signature
```c
void C_ClearDiffraction(
    TOrcFxAPIHandle DiffractionHandle,
    int *lpStatus
);
```

## Description
`C_ClearDiffraction` returns all data to their default values. This is equivalent to selecting **File | New** from OrcaWave.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| DiffractionHandle | TOrcFxAPIHandle | IN | The diffraction handle returned by `C_CreateDiffraction`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_CreateDiffraction.md]] -- creates a diffraction object
