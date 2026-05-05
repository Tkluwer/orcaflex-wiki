---
title: "C_ExecutePostCalculationActions"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_ExecutePostCalculationActions(TOrcFxAPIHandle ModelHandle, LPCTSTR lpFileName, TStringProgressHandlerProc ReportProgressProc, int ActionType, BOOL TreatExecutionErrorsAsWarnings, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_ExecutePostCalculationActions.htm"
source_hash: "1af30440becb7a2e18f1db542b02a3716a3b8340.html"
topics: ["calculation", "post-calculation", "actions"]
related_functions: []
---
# C_ExecutePostCalculationActions

## Signature
```c
void C_ExecutePostCalculationActions(
    TOrcFxAPIHandle ModelHandle,
    LPCTSTR lpFileName,
    TStringProgressHandlerProc ReportProgressProc,
    int ActionType,
    BOOL TreatExecutionErrorsAsWarnings,
    int *lpStatus
);
```

## Description
`C_ExecutePostCalculationActions` executes post-calculation actions associated with a model.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpFileName | LPCTSTR | IN | The name of the simulation file associated with the model. This name will be passed to the post calculation action. |
| ReportProgressProc | TStringProgressHandlerProc | IN | A callback function to handle notifications of the progress of the actions. If you do not want to receive such notifications, pass `NULL`. |
| ActionType | int | IN | Either `atInProcPython` or `atCmdScript`. These constants are defined in the C++ header file `OrcFxAPI.h`. |
| TreatExecutionErrorsAsWarnings | BOOL | IN | Pass `TRUE` if you wish errors that occur during action execution to be treated as OrcaFlex warnings. Pass `FALSE` if you want such errors to be treated as errors, with error code returned in this function's status value. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |
