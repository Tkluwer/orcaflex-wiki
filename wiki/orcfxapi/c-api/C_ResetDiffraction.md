---
title: "C_ResetDiffraction"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_ResetDiffraction(TOrcFxAPIHandle DiffractionHandle, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_ResetDiffraction.htm"
source_hash: "5124c60370c6a77b789e00d03d76bdc4f36047c2.html"
topics: [diffraction, reset, state-management]
related_functions: ["C_GetDiffractionState.md", "C_CreateDiffraction.md"]
---
# C_ResetDiffraction

## Signature
```c
void C_ResetDiffraction(
    TOrcFxAPIHandle DiffractionHandle,
    int *lpStatus
);
```

## Description
`C_ResetDiffraction` discards any active calculation and returns the diffraction object to the `dsReset` state.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| DiffractionHandle | TOrcFxAPIHandle | IN | The diffraction handle returned by `C_CreateDiffraction`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[C_GetDiffractionState.md]] -- query the current diffraction state
- [[C_CreateDiffraction.md]] -- create a diffraction object
