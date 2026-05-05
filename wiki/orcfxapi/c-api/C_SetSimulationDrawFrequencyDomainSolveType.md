---
title: "C_SetSimulationDrawFrequencyDomainSolveType"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SetSimulationDrawFrequencyDomainSolveType(TOrcFxAPIHandle ModelHandle, int Value, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SetSimulationDrawFrequencyDomainSolveType.htm"
source_hash: "862adf899e98b0fd0fa941073977abecb13ccf9f.html"
topics: [set, drawing, frequency-domain, solve-type, view]
related_functions: ["C_GetSimulationDrawFrequencyDomainSolveType.md", "C_SetSimulationDrawTime.md", "C_CreateModel3DViewBitmap.md", "C_SaveModel3DViewBitmapToFile.md"]
---
# C_SetSimulationDrawFrequencyDomainSolveType

## Signature
```c
void C_SetSimulationDrawFrequencyDomainSolveType(
    TOrcFxAPIHandle ModelHandle,
    int Value,
    int *lpStatus
);
```

## Description
`C_SetSimulationDrawFrequencyDomainSolveType` sets the model's frequency domain solve type used for drawing.

> **Note:** This function, and the state that it refers to, are only relevant when working with frequency domain simulations that use the low frequency, combined linearisation solution frequencies. In this particular scenario both wave frequency and low frequency solves have been performed, and it is necessary to specify which solve is used for drawing.

The solve type controls the way drawing functions (`C_CreateModel3DViewBitmap`, `C_SaveModel3DViewBitmapToFile`, etc.) behave. These functions draw an OrcaFlex model and the frequency domain solve type is controlled by this function. The `C_GetSimulationDrawFrequencyDomainSolveType` function can be called to retrieve the current value of solve type.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| Value | int | IN | The solve type used by drawing functions. Subsequent calls to drawing functions will use the solve type specified by this parameter when drawing the model. Must be one of: `fdstLatest`, `fdstWaveFrequency` or `fdstLowFrequency`, as documented for the `TObjectExtra2` structure. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[C_GetSimulationDrawFrequencyDomainSolveType.md]] -- get the current solve type
- [[C_SetSimulationDrawTime.md]] -- set the simulation draw time
- [[C_CreateModel3DViewBitmap.md]] -- create a 3D view bitmap
- [[C_SaveModel3DViewBitmapMem.md]] -- save 3D view bitmap to memory
- [[C_SaveModel3DViewBitmapToFile.md]] -- save 3D view bitmap to file
- [[C_SaveModel3DViewMetafileMem.md]] -- save metafile to memory
- [[C_SaveModel3DViewMetafileToFile.md]] -- save metafile to file
- [[C_DrawModel3DViewToBitmapCanvas.md]] -- draw 3D view to canvas
