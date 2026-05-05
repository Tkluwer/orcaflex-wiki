---
title: "C_GetSimulationDrawFrequencyDomainSolveType"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "int C_GetSimulationDrawFrequencyDomainSolveType(TOrcFxAPIHandle ModelHandle, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetSimulationDrawFrequencyDomainSolveType.htm"
source_hash: "bff12ba4bbb854c732a55fc3fbfa224c105d5802.html"
topics: [c-api, drawing, frequency-domain, model]
related_functions: ["C_SetSimulationDrawFrequencyDomainSolveType.md", "C_CreateModel3DViewBitmap.md", "C_SaveModel3DViewBitmapToFile.md"]
---
# C_GetSimulationDrawFrequencyDomainSolveType

## Signature
```c
int C_GetSimulationDrawFrequencyDomainSolveType(
    TOrcFxAPIHandle ModelHandle,
    int *lpStatus
);
```

## Description
`C_GetSimulationDrawFrequencyDomainSolveType` retrieves the model's frequency domain solve type used for drawing.

> **Note**: This function, and the state that it refers to, are only relevant when working with frequency domain simulations that use the low frequency, combined linearisation solution frequencies. In this particular scenario both wave frequency and low frequency solves have been performed, and it is necessary to specify which solve is used for drawing.

The solve type controls the way drawing functions ([[C_CreateModel3DViewBitmap.md]], [[C_SaveModel3DViewBitmapToFile.md]], etc.) behave. These functions draw an OrcaFlex model and the frequency domain solve type is controlled by this function. The [[C_SetSimulationDrawFrequencyDomainSolveType.md]] function can be called to set the current value of solve type.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| int | The current value of solve type. See [[C_SetSimulationDrawFrequencyDomainSolveType.md]] for details. |

## Notes
The Unicode function name is `C_GetSimulationDrawFrequencyDomainSolveTypeW` and the ANSI function name is `C_GetSimulationDrawFrequencyDomainSolveTypeA`.

## See Also
- [[C_CreateModel3DViewBitmap.md]] -- creates a 3D view bitmap
- [[C_DrawModel3DViewToBitmapCanvas.md]] -- draws a 3D view to a bitmap canvas
- [[C_SaveModel3DViewBitmapMem.md]] -- saves a 3D view bitmap to memory
- [[C_SaveModel3DViewBitmapToFile.md]] -- saves a 3D view bitmap to a file
- [[C_SaveModel3DViewMetafileMem.md]] -- saves a 3D view metafile to memory
- [[C_SaveModel3DViewMetafileToFile.md]] -- saves a 3D view metafile to a file
- [[C_SetSimulationDrawFrequencyDomainSolveType.md]] -- sets the frequency domain solve type for drawing
- [[C_SetSimulationDrawTime.md]] -- sets the simulation draw time
