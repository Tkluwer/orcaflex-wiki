---
title: "C_DestroyDiffraction"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_DestroyDiffraction(TOrcFxAPIHandle DiffractionHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_DestroyDiffraction.htm"
source_hash: "200d27c37ae988d1d71175bdc5d842031e349792.html"
topics: ["diffraction", "destroy"]
related_functions: ["C_CreateDiffraction.md"]
---
# C_DestroyDiffraction

## Signature
```c
void C_DestroyDiffraction(
    TOrcFxAPIHandle DiffractionHandle,
    int *lpStatus
);
```

## Description
`C_DestroyDiffraction` disposes of the resources associated with a diffraction analysis object.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| DiffractionHandle | TOrcFxAPIHandle | IN | The handle of the diffraction analysis object to destroy. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_CreateDiffraction.md]] -- creates a diffraction analysis object
