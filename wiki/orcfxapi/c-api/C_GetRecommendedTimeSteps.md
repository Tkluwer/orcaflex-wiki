---
title: "C_GetRecommendedTimeSteps"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetRecommendedTimeSteps(TOrcFxAPIHandle ModelHandle, TTimeSteps *lpTimeSteps, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetRecommendedTimeSteps.htm"
source_hash: "9f95dca5e5fc9e37c4b80ae71f3683af5508b067.html"
topics: [c-api, calculation, time-steps]
related_functions: ["C_CalculateStatics.md", "C_RunSimulation2.md", "C_SetDataDouble.md"]
---
# C_GetRecommendedTimeSteps

## Signature
```c
void C_GetRecommendedTimeSteps(
    TOrcFxAPIHandle ModelHandle,
    TTimeSteps *lpTimeSteps,
    int *lpStatus
);
```

## Description
`C_GetRecommendedTimeSteps` gets the recommended simulation time steps for a model. This function must be called immediately following a successful call to [[C_CalculateStatics.md]].

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpTimeSteps | TTimeSteps* | OUT | Points to a structure in which the recommended time steps will be returned. Before calling the function, set the `Size` member of the `TTimeSteps` structure to `sizeof(TTimeSteps)`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Recommended time steps are returned via `lpTimeSteps`, and status via `lpStatus`. |

## Remarks
If the call to `C_GetRecommendedTimeSteps` is successful then you can call [[C_SetDataDouble.md]] to set the time steps to the recommended values and then start the simulation. For example:

```c
TTimeSteps TimeSteps;
TimeSteps.Size = sizeof(TTimeSteps);
C_GetRecommendedTimeSteps(ModelHandle, &TimeSteps, &Status);
CheckStatus(Status);

C_SetDataDouble(GeneralHandle, "InnerTimeStep", 0, TimeSteps.InnerTimeStep, &Status);
CheckStatus(Status);

C_SetDataDouble(GeneralHandle, "OuterTimeStep", 0, TimeSteps.OuterTimeStep, &Status);
CheckStatus(Status);

C_RunSimulation2(ModelHandle, NULL, NULL, &Status);
CheckStatus(Status);
```

## Notes
The Unicode function name is `C_GetRecommendedTimeStepsW` and the ANSI function name is `C_GetRecommendedTimeStepsA`.

## See Also
- [[C_CalculateStatics.md]] -- calculates statics (required before calling this function)
- [[C_RunSimulation2.md]] -- runs a simulation
- [[C_SetDataDouble.md]] -- sets a floating point data item
- [[TTimeSteps.md]] -- structure holding the time step values
