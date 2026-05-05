---
title: "C_GetModeLoad"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetModeLoad(TOrcFxAPIHandle ModesHandle, int Index, TModeLoad *lpLoad, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetModeLoad.htm"
source_hash: "f21f12c5e56d7509d3a56b92c78f50d9ea69c16d.html"
topics: [c-api, modes, modal-analysis, mode-load]
related_functions: ["C_CreateModes.md", "C_GetModeLoadOutputPoints.md"]
---
# C_GetModeLoad

## Signature
```c
void C_GetModeLoad(
    TOrcFxAPIHandle ModesHandle,
    int Index,
    TModeLoad *lpLoad,
    int *lpStatus
);
```

## Description
Call `C_GetModeLoad` to obtain the mode loads for an individual mode.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModesHandle | TOrcFxAPIHandle | IN | Handle to the modal analysis which was created by the call to `C_CreateModes`. |
| Index | int | IN | The index of the individual mode for which details are required. The index must be in the range 0 to `ModeCount-1` inclusive, where `ModeCount` is the number of modes extracted in the modal analysis, as returned by the call to `C_CreateModes`. Note that `Index` is not the same as the mode number. |
| lpLoad | TModeLoad* | OUT | Points to an array of `TModeLoad` of length `OutputPointCount`, where `OutputPointCount` is the number of output points. The number of output points is obtained by calling `C_GetModeLoadOutputPoints`. The function populates the supplied memory block with the mode loads. The output array is indexed in exactly the same way as the array returned by `C_GetModeLoadOutputPoints`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Mode loads are returned via `lpLoad`, and status via `lpStatus`. |

## See Also
- [[C_CreateModes.md]] -- creates a modal analysis
- [[C_GetModeLoadOutputPoints.md]] -- gets mode load output points and count
