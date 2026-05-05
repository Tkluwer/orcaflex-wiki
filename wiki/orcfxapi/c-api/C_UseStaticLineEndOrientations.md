---
title: "C_UseStaticLineEndOrientations"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_UseStaticLineEndOrientations(TOrcFxAPIHandle ModelHandle, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_UseStaticLineEndOrientations.htm"
source_hash: "6389bbcb8b1f715e8863eeed25bc54b2563fc3bb.html"
topics: [statics, line-end-orientations, calculation]
related_functions: ["C_UseCalculatedPositionsForStatics.md"]
---
# C_UseStaticLineEndOrientations

## Signature
```c
void C_UseStaticLineEndOrientations(
    TOrcFxAPIHandle ModelHandle,
    int *lpStatus
);
```

## Description
Calling `C_UseStaticLineEndOrientations` is equivalent to clicking the **Model | Use static line end orientations** menu item in OrcaFlex. This function is available when the model is in static state.

For more details see the OrcaFlex documentation.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[C_UseCalculatedPositionsForStatics.md]] -- use calculated positions for statics
