---
title: "C_GetModeSummary"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetModeSummary(TOrcFxAPIHandle ModesHandle, int *lpNumbers, double *lpPeriods, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetModeSummary.htm"
source_hash: "811e8015add1828e7ee11b5199ee914b475e31f9.html"
topics: [c-api, modes, modal-analysis, summary]
related_functions: ["C_CreateModes.md", "C_DestroyModes.md", "C_GetModeDegreeOfFreedomDetails.md", "C_GetModeDetails.md"]
---
# C_GetModeSummary

## Signature
```c
void C_GetModeSummary(
    TOrcFxAPIHandle ModesHandle,
    int *lpNumbers,
    double *lpPeriods,
    int *lpStatus
);
```

## Description
Call `C_GetModeSummary` to obtain arrays of mode number and mode period for a modal analysis.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModesHandle | TOrcFxAPIHandle | IN | Handle to the modal analysis which was created by the call to `C_CreateModes`. |
| lpNumbers | int* | OUT | Points to an array of `int` of length `ModeCount`, where `ModeCount` is the number of modes extracted in the modal analysis, as returned by the call to `C_CreateModes`. The function populates the array with the mode numbers of the extracted modes. The fundamental mode has mode number of 1. It is the caller's responsibility to allocate this memory block. If the mode numbers are not required then `NULL` should be passed. |
| lpPeriods | double* | OUT | Points to an array of `double` of length `ModeCount`. The function populates the array with the periods of the extracted modes. It is the caller's responsibility to allocate this memory block. If the periods are not required then `NULL` should be passed. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Mode numbers and periods are returned via `lpNumbers` and `lpPeriods`, and status via `lpStatus`. |

## Notes
The mode number and period arrays are indexed on the mode index rather than the mode number. For example, suppose that the call to `C_CreateModes` specifies a first mode number of 7 and a last mode number of 9. Then `ModeCount` is equal to 3, the mode number array will be [7, 8, 9] and the mode period array will be [T7, T8, T9] where Tk is the period of mode number k.

## See Also
- [[C_CreateModes.md]] -- creates a modal analysis
- [[C_DestroyModes.md]] -- destroys a modal analysis
- [[C_GetModeDegreeOfFreedomDetails.md]] -- gets node numbers and DOF identifiers
- [[C_GetModeDetails.md]] -- gets details of an individual mode
