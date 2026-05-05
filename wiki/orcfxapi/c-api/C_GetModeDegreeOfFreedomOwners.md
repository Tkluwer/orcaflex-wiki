---
title: "C_GetModeDegreeOfFreedomOwners"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetModeDegreeOfFreedomOwners(TOrcFxAPIHandle ModesHandle, TOrcFxAPIHandle *lpOwners, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetModeDegreeOfFreedomOwners.htm"
source_hash: "061e986c2c8a94056e140679b318fe032e75178a.html"
topics: [c-api, modes, modal-analysis, degrees-of-freedom]
related_functions: ["C_CreateModes.md", "C_DestroyModes.md", "C_GetModeDegreeOfFreedomDetails.md", "C_GetModeDetails.md", "C_GetModeSummary.md"]
---
# C_GetModeDegreeOfFreedomOwners

## Signature
```c
void C_GetModeDegreeOfFreedomOwners(
    TOrcFxAPIHandle ModesHandle,
    TOrcFxAPIHandle *lpOwners,
    int *lpStatus
);
```

## Description
Call `C_GetModeDegreeOfFreedomOwners` to obtain the object handle associated with each degree of freedom of a modal analysis.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModesHandle | TOrcFxAPIHandle | IN | Handle to the modal analysis which was created by the call to `C_CreateModes`. |
| lpOwners | TOrcFxAPIHandle* | OUT | Points to an array of `TOrcFxAPIHandle` of length `DOFcount`, where `DOFcount` is the number of degrees of freedom as returned by the call to `C_CreateModes`. The function populates the array with the object handle associated with each degree of freedom. The output array is indexed in exactly the same way as the arrays returned by `C_GetModeDegreeOfFreedomDetails`. It is the caller's responsibility to allocate this memory block. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Owner handles are returned via `lpOwners`, and status via `lpStatus`. |

## See Also
- [[C_CreateModes.md]] -- creates a modal analysis
- [[C_DestroyModes.md]] -- destroys a modal analysis
- [[C_GetModeDegreeOfFreedomDetails.md]] -- gets node numbers and DOF identifiers
- [[C_GetModeDetails.md]] -- gets details of an individual mode
- [[C_GetModeSummary.md]] -- gets a summary of the modal analysis
