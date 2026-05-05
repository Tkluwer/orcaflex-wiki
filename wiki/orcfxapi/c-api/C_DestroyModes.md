---
title: "C_DestroyModes"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_DestroyModes(TOrcFxAPIHandle ModesHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_DestroyModes.htm"
source_hash: "1b8c1b48b5aaeaf11454d6c1a2065c10f1fccf59.html"
topics: ["calculation", "modal-analysis", "destroy"]
related_functions: ["C_CreateModes.md", "C_GetModeDegreeOfFreedomDetails.md", "C_GetModeDetails.md", "C_GetModeSummary.md"]
---
# C_DestroyModes

## Signature
```c
void C_DestroyModes(
    TOrcFxAPIHandle ModesHandle,
    int *lpStatus
);
```

## Description
`C_DestroyModes` frees the internal memory that was created by a successful call to `C_CreateModes`. When you have finished extracting modal analysis results (calls to `C_GetModeDegreeOfFreedomDetails`, `C_GetModeDetails` and `C_GetModeSummary`) you should call this procedure. If the original call to `C_CreateModes` failed and returned an error in the `lpStatus` parameter then this procedure should not be called. After a successful call to `C_DestroyModes` the specified `ModesHandle` is no longer valid.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModesHandle | TOrcFxAPIHandle | IN | Handle to the modal analysis which was created by the call to `C_CreateModes`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_CreateModes.md]] -- performs a modal analysis
- [[C_GetModeDegreeOfFreedomDetails.md]] -- gets degree of freedom details
- [[C_GetModeDetails.md]] -- gets mode details
- [[C_GetModeSummary.md]] -- gets mode summary
