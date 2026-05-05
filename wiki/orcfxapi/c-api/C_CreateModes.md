---
title: "C_CreateModes"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_CreateModes(TOrcFxAPIHandle ObjectHandle, const TModalAnalysisSpecification *lpSpecification, TOrcFxAPIHandle *lpModesHandle, int *lpDegreeOfFreedomCount, int *lpModeCount, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_CreateModes.htm"
source_hash: "c324d822b90afb26259e70595fa951605e5dad99.html"
topics: ["calculation", "modal-analysis", "modes"]
related_functions: ["C_DestroyModes.md", "C_GetModeDegreeOfFreedomDetails.md", "C_GetModeDetails.md", "C_GetModeSummary.md"]
---
# C_CreateModes

## Signature
```c
void C_CreateModes(
    TOrcFxAPIHandle ObjectHandle,
    const TModalAnalysisSpecification *lpSpecification,
    TOrcFxAPIHandle *lpModesHandle,
    int *lpDegreeOfFreedomCount,
    int *lpModeCount,
    int *lpStatus
);
```

## Description
Call `C_CreateModes` to perform a modal analysis. After performing the modal analysis, results are extracted by calls to `C_GetModeDegreeOfFreedomDetails`, `C_GetModeDetails` and `C_GetModeSummary`. After all results have been extracted you must call `C_DestroyModes` to free memory allocated by `C_CreateModes`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object on which to perform modal analysis. This must be the handle of a line (for single line analysis) or a model (for whole system analysis). |
| lpSpecification | const TModalAnalysisSpecification* | IN | Points to a structure holding the specification of the modal analysis to be performed. This parameter allows you to determine which modes are extracted and whether or not mode shapes are calculated. See `TModalAnalysisSpecification` for details. If `NULL` is passed then mode shapes will be calculated and all modes will be extracted. |
| lpModesHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which a handle to the modal analysis will be returned. You must store this value since it is needed when calling `C_GetModeDegreeOfFreedomDetails`, `C_GetModeDetails` and `C_GetModeSummary`. When you have finished using the handle you must call `C_DestroyModes`. |
| lpDegreeOfFreedomCount | int* | OUT | Points to a variable in which the number of degrees of freedom is returned. This is typically used to allocate memory for the mode shape arrays in `TModeDetails` and the arrays returned by `C_GetModeDegreeOfFreedomDetails`. |
| lpModeCount | int* | OUT | Points to a variable in which the number of modes extracted by the modal analysis is returned. This is typically used to allocate memory for the arrays returned by `C_GetModeSummary`. It is also used to determine the range of allowable indices for calls to `C_GetModeDetails`. This parameter can be `NULL` if you do not need to know the number of modes extracted. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_DestroyModes.md]] -- frees memory allocated by this function
- [[C_GetModeDegreeOfFreedomDetails.md]] -- gets degree of freedom details
- [[C_GetModeDetails.md]] -- gets mode details
- [[C_GetModeSummary.md]] -- gets mode summary
