---
title: "C_GetModeLoadOutputPoints"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetModeLoadOutputPoints(TOrcFxAPIHandle ModesHandle, int *lpOutputPointCount, TModeLoadOutputPoint *lpLoadOutputPoints, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetModeLoadOutputPoints.htm"
source_hash: "e53b33351607fb65e03a2e1a975a104c4b7a0656.html"
topics: [c-api, modes, modal-analysis, mode-load, output-points]
related_functions: ["C_CreateModes.md", "C_GetModeLoad.md"]
---
# C_GetModeLoadOutputPoints

## Signature
```c
void C_GetModeLoadOutputPoints(
    TOrcFxAPIHandle ModesHandle,
    int *lpOutputPointCount,
    TModeLoadOutputPoint *lpLoadOutputPoints,
    int *lpStatus
);
```

## Description
Call `C_GetModeLoadOutputPoints` to obtain an array describing the mode load output points.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModesHandle | TOrcFxAPIHandle | IN | Handle to the modal analysis which was created by the call to `C_CreateModes`. |
| lpOutputPointCount | int* | OUT | Points to a variable in which the number of mode load output points will be returned. If the number of mode load output points is not required then `NULL` should be passed. |
| lpLoadOutputPoints | TModeLoadOutputPoint* | OUT | Points to an array of `TModeLoadOutputPoint` of length `OutputPointCount`. The function populates the supplied memory block with details of the mode load output points. If the output point details are not required, then `NULL` should be passed. The output array is indexed in exactly the same way as the array returned by `C_GetModeLoad`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The count is returned via `lpOutputPointCount`, output points via `lpLoadOutputPoints`, and status via `lpStatus`. |

## See Also
- [[C_CreateModes.md]] -- creates a modal analysis
- [[C_GetModeLoad.md]] -- gets mode loads for an individual mode
