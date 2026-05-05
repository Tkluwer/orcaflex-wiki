---
title: "C_GetModeDegreeOfFreedomDetails"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetModeDegreeOfFreedomDetails(TOrcFxAPIHandle ModesHandle, int *lpNodeNumbers, int *lpDOFs, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetModeDegreeOfFreedomDetails.htm"
source_hash: "5347bc39d15abefeb8cc509b99c871a3ffbbd18c.html"
topics: [c-api, modes, modal-analysis, degrees-of-freedom]
related_functions: ["C_CreateModes.md", "C_DestroyModes.md", "C_GetModeDegreeOfFreedomOwners.md", "C_GetModeDetails.md", "C_GetModeSummary.md"]
---
# C_GetModeDegreeOfFreedomDetails

## Signature
```c
void C_GetModeDegreeOfFreedomDetails(
    TOrcFxAPIHandle ModesHandle,
    int *lpNodeNumbers,
    int *lpDOFs,
    int *lpStatus
);
```

## Description
Call `C_GetModeDegreeOfFreedomDetails` to obtain the node number and degree of freedom identifier for each degree of freedom of a modal analysis.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModesHandle | TOrcFxAPIHandle | IN | Handle to the modal analysis which was created by the call to `C_CreateModes`. |
| lpNodeNumbers | int* | OUT | Points to an array of `int` of length `DOFcount`, where `DOFcount` is the number of degrees of freedom as returned by the call to `C_CreateModes`. The function populates the array with the node numbers of each degree of freedom. The first node (End A) is numbered 1, the next node is numbered 2 and so on. If the degree of freedom is not owned by a line then the value -1 is returned. For whole system modal analysis you may also need to call `C_GetModeDegreeOfFreedomOwners`. It is the caller's responsibility to allocate this memory block. If the node numbers are not required then `NULL` should be passed. |
| lpDOFs | int* | OUT | Points to an array of `int` of length `DOFcount`, where `DOFcount` is the number of degrees of freedom. The function populates the array with the identifiers of each degree of freedom. A degree of freedom identifier is an integer between 1 and 6. Identifiers 1, 2 and 3 refer to the translational degrees of freedom X, Y and Z, respectively. Identifiers 4, 5 and 6 refer to the rotational degrees of freedom of rotations about X, Y and Z, respectively. It is the caller's responsibility to allocate this memory block. If the degree of freedom identifiers are not required then `NULL` should be passed. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Results are returned via `lpNodeNumbers` and `lpDOFs`, and status via `lpStatus`. |

## Notes
This function is typically used to interpret the mode shapes returned by calls to `C_GetModeDetails`. For example consider a very simple example of a line with 4 nodes, pinned at End A, with End B free and without torsion included. For such a line the node numbers array is `[2, 2, 2, 3, 3, 3, 4, 4, 4]`, the DOFs array is `[1, 2, 3, 1, 2, 3, 1, 2, 3]` and a typical mode shape array for mode 1 might be `[0.297, 0.0, 0.0, 0.635, 0.0, 0.0, 1.0, 0.0, 0.0]`.

Now consider the first element of each of these three arrays, that with index 0. The node number is 2, the degree of freedom identifier is 1 and the mode shape is 0.297. This, therefore, describes a modal offset of 0.297 in X for node 2, of 0.635 in X for node 3 and of 1.0 in X for node 4.

This simple case has symmetry in the XY plane and so the fundamental mode is actually a paired mode. Consequently the shape array for mode 2 will be `[0.0, 0.297, 0.0, 0.0, 0.635, 0.0, 0.0, 1.0, 0.0]`. For this mode shape all offsets are in the Y direction as indicated by the degree of freedom identifier being 2.

## See Also
- [[C_CreateModes.md]] -- creates a modal analysis
- [[C_DestroyModes.md]] -- destroys a modal analysis
- [[C_GetModeDegreeOfFreedomOwners.md]] -- gets the object owners of degrees of freedom
- [[C_GetModeDetails.md]] -- gets details of an individual mode
- [[C_GetModeSummary.md]] -- gets a summary of the modal analysis
