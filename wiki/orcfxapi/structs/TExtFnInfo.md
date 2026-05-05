---
title: "TExtFnInfo"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TExtFnInfo.htm"
source_hash: "652f62e4b043071d7d7cbde4358d1f50653c86b8.html"
topics: ["struct", "external-function", "callback"]
related_functions: ["../c-api/C_RegisterExternalFunctionResult.md", "../c-api/C_GetTimeHistory2.md", "../c-api/C_RecordExternalFunctionError.md"]
---
# TExtFnInfo

## Purpose
`TExtFnInfo` is the data structure passed to an OrcaFlex External Function.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | const int | Specifies the size, in bytes, of this data structure. Set by OrcaFlex. Must not be altered. |
| Action | const int | Specifies what action the external function is to perform: `eaRegisterResults`, `eaInitialise`, `eaCalculate`, `eaLogResultCreate`, `eaLogResultDestroy`, `eaDeriveResults`, `eaFinalise`, `eaStoreStateCreate`, `eaStoreStateDestroy`, `eaCalculateNominalValue`, `eaTrackCalculation`. Must not be altered. |
| SimulationTime | const double | The current simulation time in the OrcaFlex model. Valid for all actions. Must not be altered. |
| Value | double | The value of the variable data item. Updated by the external function on `eaCalculate`. On `eaInitialise` it is set to the initial value from the data form. |
| Successful | const BOOL | Private member. Must not be altered. Call `C_RecordExternalFunctionError` if unable to calculate Value. |
| ObjectHandle | const TOrcFxAPIHandle | The handle of the OrcaFlex object requesting variable data values. Valid for all actions. Must not be altered. |
| lpObjectExtra | const TObjectExtra2 * const | Extra information about the object requesting variable data values. NULL if no extra information. Valid for all actions. Must not be altered. |
| lpObjectParameters | const TCHAR * const | A null-terminated string containing the `ExternalFunctionParameters` tag. Valid for all actions. Must not be altered. |
| lpWorkingDataHandle | const void * const | Private member. Must not be altered. |
| lpData | void * | Can be used for storing information private to the external function. OrcaFlex makes no use of this member. |
| lpDataSourceName | const TCHAR * const | The name of the variable data source. Valid for all actions. Must not be altered. |
| lpStateData | void * | Used for storing state information to the OrcaFlex simulation file. Only used during `eaInitialise`, `eaStoreStateCreate` and `eaStoreStateDelete`. |
| LengthOfStateData | int | Used for storing state information to the OrcaFlex simulation file. Only used during `eaInitialise`, `eaStoreStateCreate` and `eaStoreStateDelete`. |
| lpDataName | const TCHAR * const | The name of the value determined by this external function (one of the `vdn` constants in `OrcFxAPI.h`). Valid for all actions. Must not be altered. |
| lpInstantaneousCalculationData | const void * const | Points to information about the OrcaFlex object's instantaneous state (position, orientation, velocity, etc.). Only defined for `eaCalculate` and `eaTrackCalculation`. Must not be altered. |
| lpModelDirectory | const TCHAR * const | The directory containing the latest OrcaFlex file. Empty string if model not yet saved. Valid for all actions. Must not be altered. |
| UpdateDuringStatics | BOOL | If TRUE, the external function will be updated during each iteration of the statics calculation. Modifiable during `eaInitialise` only for vessels, 6D buoys, wings and line applied loads. |
| lpLogData | void * | Used for storing data in the simulation file for later derivation of results. Only valid for `eaDeriveResult`, `eaLogResultCreate` and `eaLogResultDestroy`. |
| LengthOfLogData | int | Used for storing data in the simulation file. Only valid for `eaDeriveResult`, `eaLogResultCreate` and `eaLogResultDestroy`. |
| ResultID | const int | Used when deriving externally calculated results from previously stored data. Only valid for `eaDeriveResult`. Must not be altered. |
| NewTimeStep | const BOOL | Flag indicating a new time step has commenced. Only used for `eaCalculate`. Must not be altered. |
| lpStructValue | void * | Used by some external functions that return more than a single value (vessel primary motion, constraint imposed motion, turbine generator/blade pitch). |
| ModelHandle | const TOrcFxAPIHandle | The handle of the OrcaFlex model. Valid for all actions. Must not be altered. |
| lpModelFileName | const TCHAR * const | The name of the latest OrcaFlex file. Empty string if not yet saved. Valid for all actions. Must not be altered. |
| DataObjectHandle | const TOrcFxAPIHandle | Usually equal to `ObjectHandle`. For externally calculated stiffness functions, this is the line type handle. Valid for all actions. Must not be altered. |
| CanResumeSimulation | BOOL | TRUE by default. Set to FALSE during `eaInitialise` if the external function does not support resuming partially run simulation files. |

## Used By
- External function callback system
- [[../c-api/C_RegisterExternalFunctionResult.md|C_RegisterExternalFunctionResult]]
- [[../c-api/C_GetTimeHistory2.md|C_GetTimeHistory2]]
- [[../c-api/C_RecordExternalFunctionError.md|C_RecordExternalFunctionError]]

## Notes
- Unicode and ANSI: The Unicode structure name is `TExtFnInfoW` and the ANSI structure name is `TExtFnInfoA`.
- This is the central structure for the OrcaFlex external function system.
- Most members marked `const` must not be altered by the external function.
- `lpStructValue` is used instead of `Value` for multi-value returns (vessel primary motion, constraint imposed motion, turbine motion).
- For vessel primary motion: `lpStructValue` points to `TExternallyCalculatedImposedMotionStructValue`.
- For turbine generator motion: `lpStructValue` points to `TScalarStructValue`.
- For turbine blade pitch (individual pitch control): `lpStructValue` points to an array of `TScalarStructValue`.
