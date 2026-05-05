---
title: "C_GetModelProperty"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetModelProperty(TOrcFxAPIHandle ObjectHandle, int PropertyId, void *lpValue, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetModelProperty.htm"
source_hash: "b7263fb8d233f813e77ce524ebe530a9301e9331.html"
topics: [c-api, model, property, query]
related_functions: []
---
# C_GetModelProperty

## Signature
```c
void C_GetModelProperty(
    TOrcFxAPIHandle ObjectHandle,
    int PropertyId,
    void *lpValue,
    int *lpStatus
);
```

## Description
Call `C_GetModelProperty` to query certain pre-defined properties of an object.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of an object. Unless indicated otherwise, this is always the handle of a model. |
| PropertyId | int | IN | Identifies the property. Can be one of the following constants defined in `OrcFxAPI.h`: `propIsTimeDomainDynamics` (1) -- whether the model's data specify time domain dynamics (lpValue: `BOOL`); `propIsFrequencyDomainDynamics` (2) -- whether the model's data specify frequency domain dynamics (lpValue: `BOOL`); `propIsDeterministicFrequencyDomainDynamics` (3) -- whether the model's data specify deterministic frequency domain dynamics (lpValue: `BOOL`); `propGeneralHandle` (4) -- handle to the general object (lpValue: `TOrcFxAPIHandle`); `propEnvironmentHandle` (5) -- handle to the environment object (lpValue: `TOrcFxAPIHandle`); `propSolidFrictionCoefficientsHandle` (6) -- handle to the solid friction coefficients object (lpValue: `TOrcFxAPIHandle`); `propLineContactHandle` (7) -- handle to the line contact object (lpValue: `TOrcFxAPIHandle`); `propCodeChecksHandle` (8) -- handle to the code checks object (lpValue: `TOrcFxAPIHandle`); `propShear7DataHandle` (9) -- handle to the Shear7 object (lpValue: `TOrcFxAPIHandle`); `propVIVADataHandle` (10) -- handle to the VIVA object (lpValue: `TOrcFxAPIHandle`); `propIsPayoutRateNonZero` (11) -- whether the line's data specify a non-zero payout rate at either end (`ObjectHandle` must be a line; lpValue: `BOOL`); `propCanResumeSimulation` (12) -- whether the simulation can be resumed after having been saved and then loaded (lpValue: `BOOL`); `propStageZeroIsBuildUp` (13) -- whether the model specifies a time domain simulation with a traditional build-up stage (lpValue: `BOOL`); `propTargetRestartStateRecordingTimes` (14) -- target simulation times where mid-simulation restart state will be recorded (lpValue: `TMemBuffer`); `propActualRestartStateRecordingTimes` (15) -- actual simulation times where mid-simulation restart state has been recorded (lpValue: `TMemBuffer`); `propEulerBucklingLimitExceededForLine` (16) -- whether the line has exceeded its Euler buckling limit (`ObjectHandle` must be a line; lpValue: `BOOL`); `propEulerBucklingLimitExceededForModel` (17) -- whether a line in the model has exceeded its Euler buckling limit (lpValue: `BOOL`). |
| lpValue | void* | OUT | Points to a variable in which the property will be returned. The type of the variable is specified in the documentation for the `PropertyId` parameter. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The property value is returned via `lpValue`, and status via `lpStatus`. |

## See Also
- (No closely related setter or complementary function.)
