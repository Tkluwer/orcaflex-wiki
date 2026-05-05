---
title: "C_GetDefaultViewParameters"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetDefaultViewParameters(TOrcFxAPIHandle ModelHandle, TViewParameters *lpViewParameters, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetDefaultViewParameters.htm"
source_hash: "f5955102f64446f12493a53bffd85a955953a14b.html"
topics: [c-api, drawing, view-parameters, 3d-view]
related_functions: ["C_CreateModel3DViewBitmap.md", "C_SaveModel3DViewBitmapMem.md", "C_SaveModel3DViewBitmapToFile.md"]
---
# C_GetDefaultViewParameters

## Signature
```c
void C_GetDefaultViewParameters(
    TOrcFxAPIHandle ModelHandle,
    TViewParameters *lpViewParameters,
    int *lpStatus
);
```

## Description
`C_GetDefaultViewParameters` gets the default view parameters for `C_CreateModel3DViewBitmap`, `C_SaveModel3DViewBitmapMem` and `C_SaveModel3DViewBitmapToFile`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of a model. This is used to set the default values for the `ViewSize`, `ViewAzimuth`, `ViewElevation` and `ViewCentre` members of the `TViewParameters` structure. |
| lpViewParameters | TViewParameters* | OUT | Points to a structure in which the default view parameters will be returned. Before calling `C_GetDefaultViewParameters`, set the `Size` member of the `TViewParameters` structure to `sizeof(TViewParameters)`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Results are returned via `lpViewParameters`, and status via `lpStatus`. |

## See Also
- [[C_CreateModel3DViewBitmap.md]] -- creates a 3D view bitmap of the model
- [[C_SaveModel3DViewBitmapMem.md]] -- saves a 3D view bitmap to memory
- [[C_SaveModel3DViewBitmapToFile.md]] -- saves a 3D view bitmap to a file
- [[TViewParameters.md]] -- structure containing view parameters
