---
title: "C_GetPanelPressureTimeHistory"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetPanelPressureTimeHistory(TOrcFxAPIHandle VesselHandle, TOrcFxAPIHandle DiffractionHandle, int ResultPanelsCount, const int *lpResultPanels, const TPeriod *lpPeriod, const TPanelPressureParameters *lpParameters, double *lpOutput, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetPanelPressureTimeHistory.htm"
source_hash: "65924d090fd19d333f4341542d2de9f4e0193fc7.html"
topics: [c-api, vessel, panel-pressure, time-history, results]
related_functions: ["C_RunSimulation2.md", "C_LoadSimulation.md", "C_CreateDiffraction.md", "C_CalculateDiffraction.md", "C_GetDiffractionOutput.md", "C_GetNumOfSamples.md"]
---
# C_GetPanelPressureTimeHistory

## Signature
```c
void C_GetPanelPressureTimeHistory(
    TOrcFxAPIHandle VesselHandle,
    TOrcFxAPIHandle DiffractionHandle,
    int ResultPanelsCount,
    const int *lpResultPanels,
    const TPeriod *lpPeriod,
    const TPanelPressureParameters *lpParameters,
    double *lpOutput,
    int *lpStatus
);
```

## Description
Call `C_GetPanelPressureTimeHistory` to calculate time domain panel pressure results for an OrcaFlex vessel.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| VesselHandle | TOrcFxAPIHandle | IN | The handle of the vessel for which you want panel pressure results. The vessel must belong to a time domain OrcaFlex model. The OrcaFlex simulation must be complete. |
| DiffractionHandle | TOrcFxAPIHandle | IN | The handle of an OrcaWave model that includes the same vessel. Can be obtained using `C_CreateDiffraction`. The OrcaWave calculation must be complete. The model must include the output option for intermediate results. |
| ResultPanelsCount | int | IN | The number of panels for which pressure is to be calculated -- i.e. the size of the `lpResultPanels` array. |
| lpResultPanels | const int* | IN | Points to an array of 0-based panel indices, of length `ResultPanelsCount`, specifying the panels for which pressure time history is to be calculated. Each index must be in range 0 to `PanelCount-1` inclusive. Each index must specify a panel belonging to the diffraction body corresponding to `VesselHandle`. |
| lpPeriod | const TPeriod* | IN | Points to a `TPeriod` variable that specifies the period of the simulation over which results are to be calculated. |
| lpParameters | const TPanelPressureParameters* | IN | Points to a `TPanelPressureParameters` structure that specifies the components of water pressure to be included in the panel pressure calculation. If diffraction is included, **wave load (1st order)** must be in the vessel's included effects. If radiation is included, **added mass and damping** must be in included effects, logging sample interval must equal the appropriate time step, and multibody constraints apply. |
| lpOutput | double* | OUT | Points to the output buffer, allocated by the caller. This is a two dimensional array with dimensions N x `ResultPanelsCount` in row-major order, where N is the number of samples for this period obtained by calling `C_GetNumOfSamples`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Results are returned via `lpOutput`, and status via `lpStatus`. |

## Notes
**Tip:** Calculating the radiation component is particularly expensive. Use `C_SetModelThreadCount` to set the number of processing threads, in order to calculate pressure results in parallel for different panels. Use `C_SetProgressHandler` to set up a handler for progress notifications.

## See Also
- [[C_RunSimulation2.md]] -- runs a simulation
- [[C_LoadSimulation.md]] -- loads an existing simulation file
- [[C_CreateDiffraction.md]] -- creates a diffraction handle
- [[C_CalculateDiffraction.md]] -- performs a diffraction calculation
- [[C_GetDiffractionOutput.md]] -- obtains diffraction output (e.g. panel count)
- [[C_GetNumOfSamples.md]] -- gets the number of samples for a period
- [[TPanelPressureParameters.md]] -- structure specifying panel pressure parameters
