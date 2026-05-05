---
title: "C_UseCalculatedPositionsForStatics"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_UseCalculatedPositionsForStatics(TOrcFxAPIHandle ModelHandle, const TUseCalculatedPositionsForStaticsParameters *lpUseCalculatedPositionsForStaticsParameters, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_UseCalculatedPositionsForStatics.htm"
source_hash: "6751f64d4a5161ab6ec58e1b70396f18ee99ebba.html"
topics: [statics, positions, starting-shape, calculation]
related_functions: ["C_SetLineUserSpecifiedStartingShape.md", "C_UseStaticLineEndOrientations.md", "C_GetDefaultUseCalculatedPositionsForStaticsParameters.md", "TUseCalculatedPositionsForStaticsParameters.md"]
---
# C_UseCalculatedPositionsForStatics

## Signature
```c
void C_UseCalculatedPositionsForStatics(
    TOrcFxAPIHandle ModelHandle,
    const TUseCalculatedPositionsForStaticsParameters *lpUseCalculatedPositionsForStaticsParameters,
    int *lpStatus
);
```

## Description
Calling `C_UseCalculatedPositionsForStatics` is equivalent to either the **Model | Use specified starting shape for lines** menu item in OrcaFlex or the **Model | Use calculated positions** menu item in OrcaFlex.

For more details see the OrcaFlex documentation.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpUseCalculatedPositionsForStaticsParameters | const TUseCalculatedPositionsForStaticsParameters* | IN | Points to a structure containing parameters to control the functionality of `C_UseCalculatedPositionsForStatics`. See `TUseCalculatedPositionsForStaticsParameters` for details. Before calling, set the `Size` member to `sizeof(TUseCalculatedPositionsForStaticsParameters)`. If `NULL`, default parameters are used (same as returned by `C_GetDefaultUseCalculatedPositionsForStaticsParameters`). |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[TUseCalculatedPositionsForStaticsParameters.md]] -- parameter struct
- [[C_GetDefaultUseCalculatedPositionsForStaticsParameters.md]] -- get default parameters
- [[C_SetLineUserSpecifiedStartingShape.md]] -- set line starting shape directly
- [[C_UseStaticLineEndOrientations.md]] -- use static line end orientations
