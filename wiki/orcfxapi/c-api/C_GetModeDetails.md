---
title: "C_GetModeDetails"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetModeDetails(TOrcFxAPIHandle ModesHandle, int Index, TModeDetails *lpDetails, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetModeDetails.htm"
source_hash: "e2ec0f1160a754713ee45b37539a769a5a4379b1.html"
topics: [c-api, modes, modal-analysis, mode-details]
related_functions: ["C_CreateModes.md", "C_DestroyModes.md", "C_GetModeDegreeOfFreedomDetails.md", "C_GetModeSummary.md"]
---
# C_GetModeDetails

## Signature
```c
void C_GetModeDetails(
    TOrcFxAPIHandle ModesHandle,
    int Index,
    TModeDetails *lpDetails,
    int *lpStatus
);
```

## Description
Call `C_GetModeDetails` to obtain the mode number, period and shape of an individual mode.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModesHandle | TOrcFxAPIHandle | IN | Handle to the modal analysis which was created by the call to `C_CreateModes`. |
| Index | int | IN | The index of the individual mode for which details are required. The index must be in the range 0 to `ModeCount-1` inclusive, where `ModeCount` is the number of modes extracted in the modal analysis, as returned by the call to `C_CreateModes`. Note that `Index` is not the same as the mode number. For example, suppose the call to `C_CreateModes` specifies a first mode number of 7 and a last mode number of 9. Then `ModeCount` is equal to 3 and `Index` can take values 0, 1 or 2 which correspond to modes numbered 7, 8 and 9 respectively. |
| lpDetails | TModeDetails* | OUT | Points to a variable in which the mode details will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Mode details are returned via `lpDetails`, and status via `lpStatus`. |

## See Also
- [[C_CreateModes.md]] -- creates a modal analysis
- [[C_DestroyModes.md]] -- destroys a modal analysis
- [[C_GetModeDegreeOfFreedomDetails.md]] -- gets node numbers and DOF identifiers
- [[C_GetModeSummary.md]] -- gets a summary of the modal analysis
