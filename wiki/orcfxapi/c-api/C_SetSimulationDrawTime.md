---
title: "C_SetSimulationDrawTime"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SetSimulationDrawTime(TOrcFxAPIHandle ModelHandle, double Value, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SetSimulationDrawTime.htm"
source_hash: "19f9f8677ba5cea1e2008cb28ca25c00a0534c04.html"
topics: [set, drawing, simulation-time, view]
related_functions: ["C_GetSimulationDrawTime.md", "C_SetSimulationDrawFrequencyDomainSolveType.md", "C_CreateModel3DViewBitmap.md", "C_SaveModel3DViewBitmapToFile.md", "C_GetModelState.md"]
---
# C_SetSimulationDrawTime

## Signature
```c
void C_SetSimulationDrawTime(
    TOrcFxAPIHandle ModelHandle,
    double Value,
    int *lpStatus
);
```

## Description
`C_SetSimulationDrawTime` sets the model's simulation draw time.

The simulation draw time controls the way drawing functions (`C_CreateModel3DViewBitmap`, `C_SaveModel3DViewBitmapToFile`, etc.) behave. These functions draw an OrcaFlex model and the simulation time used for this drawing is controlled by this function. This allows you to produce drawings of the OrcaFlex model at a number of different points of a simulation. The `C_GetSimulationDrawTime` function can be called to retrieve the current value of simulation draw time.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| Value | double | IN | The simulation time used by drawing functions. Subsequent calls to drawing functions will use the time specified by this parameter when drawing the model. If the simulation draw time is before the start of the simulation then the model will be drawn at the simulation start (i.e. the beginning of the build-up period). Likewise if the simulation draw time is after the end of the simulation then the model will be drawn at the simulation end. If you wish to draw the model in its latest state then you should pass `OrcinaDefaultReal()` for this parameter. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## Notes on "Latest State"
By latest state we mean the configuration of the model after the latest calculation. In more detail:
1. If the model is in reset state then the reset model configuration is used.
2. If the model is calculating statics then the configuration of the model after the latest iteration of the static calculation is used.
3. If the model has successfully completed statics and the simulation has not been started then the static configuration is used.
4. If a simulation is active (i.e. if `C_GetModelState` returns a value >= `msRunningSimulation`) then the configuration of the model after the latest time step of the simulation is used.

## See Also
- [[C_GetSimulationDrawTime.md]] -- get the current draw time
- [[C_SetSimulationDrawFrequencyDomainSolveType.md]] -- set frequency domain solve type for drawing
- [[C_CreateModel3DViewBitmap.md]] -- create a 3D view bitmap
- [[C_SaveModel3DViewBitmapMem.md]] -- save 3D view bitmap to memory
- [[C_SaveModel3DViewBitmapToFile.md]] -- save 3D view bitmap to file
- [[C_SaveModel3DViewMetafileMem.md]] -- save metafile to memory
- [[C_SaveModel3DViewMetafileToFile.md]] -- save metafile to file
- [[C_DrawModel3DViewToBitmapCanvas.md]] -- draw 3D view to canvas
- [[C_GetModelState.md]] -- get model state
