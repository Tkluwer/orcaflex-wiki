---
title: "C_GetDefaultUseCalculatedPositionsForStaticsParameters"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetDefaultUseCalculatedPositionsForStaticsParameters(TUseCalculatedPositionsForStaticsParameters *lpUseCalculatedPositionsForStaticsParameters, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetDefaultUseCalculatedPositionsForStaticsParameters.htm"
source_hash: "35e5579dcf46cc7d822ef5a8a86931587ac33c65.html"
topics: [c-api, calculation, statics, default-parameters]
related_functions: ["C_UseCalculatedPositionsForStatics.md"]
---
# C_GetDefaultUseCalculatedPositionsForStaticsParameters

## Signature
```c
void C_GetDefaultUseCalculatedPositionsForStaticsParameters(
    TUseCalculatedPositionsForStaticsParameters *lpUseCalculatedPositionsForStaticsParameters,
    int *lpStatus
);
```

## Description
Call `C_GetDefaultUseCalculatedPositionsForStaticsParameters` to get the default parameters for `C_UseCalculatedPositionsForStatics`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| lpUseCalculatedPositionsForStaticsParameters | TUseCalculatedPositionsForStaticsParameters* | OUT | Points to a structure in which the default parameters will be returned. Before calling `C_GetDefaultUseCalculatedPositionsForStaticsParameters`, set the `Size` member of the `TUseCalculatedPositionsForStaticsParameters` structure to `sizeof(TUseCalculatedPositionsForStaticsParameters)`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Results are returned via `lpUseCalculatedPositionsForStaticsParameters`, and status via `lpStatus`. |

## See Also
- [[C_UseCalculatedPositionsForStatics.md]] -- uses calculated positions for statics
- [[TUseCalculatedPositionsForStaticsParameters.md]] -- structure containing the parameters
