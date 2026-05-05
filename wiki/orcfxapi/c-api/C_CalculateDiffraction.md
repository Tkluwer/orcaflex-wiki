---
title: "C_CalculateDiffraction"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_CalculateDiffraction(TOrcFxAPIHandle DiffractionHandle, TStringProgressHandlerProc DiffractionProgressHandlerProc, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_CalculateDiffraction.htm"
source_hash: "0bdecb3fad0d655ef76bf192f9193404240ceb4f.html"
topics: ["diffraction", "calculation"]
related_functions: ["C_CreateDiffraction.md", "C_GetDiffractionOutput.md", "C_LoadDiffractionData.md", "C_LoadDiffractionResults.md", "C_ResetDiffraction.md"]
---
# C_CalculateDiffraction

## Signature
```c
void C_CalculateDiffraction(
    TOrcFxAPIHandle DiffractionHandle,
    TStringProgressHandlerProc DiffractionProgressHandlerProc,
    int *lpStatus
);
```

## Description
`C_CalculateDiffraction` is called to perform a diffraction calculation after creating and populating a diffraction object, or loading existing diffraction data with `C_LoadDiffractionData`. Results of the calculation are obtained by calling `C_GetDiffractionOutput`. The results can be saved to file by calling `C_LoadDiffractionResults`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| DiffractionHandle | TOrcFxAPIHandle | IN | The diffraction handle returned by `C_CreateDiffraction`. |
| DiffractionProgressHandlerProc | TStringProgressHandlerProc | IN | A callback function to handle notifications of the progress of the diffraction calculation. If you do not want to receive such notifications, pass `NULL`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## Notes
The Unicode function name is `C_CalculateDiffractionW` and the ANSI function name is `C_CalculateDiffractionA`.

## See Also
- [[C_ResetDiffraction.md]] -- resets the diffraction calculation
- [[C_CreateDiffraction.md]] -- creates a diffraction object
- [[C_GetDiffractionOutput.md]] -- retrieves diffraction results
