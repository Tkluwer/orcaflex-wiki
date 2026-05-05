---
title: "C_ProcessBatchScript"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_ProcessBatchScript(TOrcFxAPIHandle ModelHandle, LPCTSTR lpBatchScriptFileName, TStringProgressHandlerProc BatchScriptProgressHandlerProc, TStaticsProgressHandlerProc StaticsProgressHandlerProc, TDynamicsProgressHandlerProc DynamicsProgressHandlerProc, const TRunSimulationParameters *lpRunSimulationParameters, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_ProcessBatchScript.htm"
source_hash: "58914f8557e4d11590480b5a2cc8134bf64f7ac4.html"
topics: [batch-script, simulation, calculation]
related_functions: ["C_CalculateStatics.md", "C_RunSimulation2.md", "StringProgressHandlerProc.md", "StaticsProgressHandlerProc.md", "DynamicsProgressHandlerProc.md", "TRunSimulationParameters.md"]
---
# C_ProcessBatchScript

## Signature
```c
void C_ProcessBatchScript(
    TOrcFxAPIHandle ModelHandle,
    LPCTSTR lpBatchScriptFileName,
    TStringProgressHandlerProc BatchScriptProgressHandlerProc,
    TStaticsProgressHandlerProc StaticsProgressHandlerProc,
    TDynamicsProgressHandlerProc DynamicsProgressHandlerProc,
    const TRunSimulationParameters *lpRunSimulationParameters,
    int *lpStatus
);
```

## Description
Call `C_ProcessBatchScript` to process an OrcaFlex batch script file. For details on OrcaFlex batch script files please refer to the OrcaFlex documentation.

If you pass the handle of an existing model for `ModelHandle` then the batch script is processed in the context of that model. That is the initial state for the batch script is the state of the model passed in this parameter. Also, once the script has finished processing the model passed in will have been modified by whatever batch script commands were processed.

Alternatively, you can pass `NULL` for this parameter, in which case an empty model is created and the script is processed in the context of this empty model.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model, or `NULL` to use an empty model. |
| lpBatchScriptFileName | LPCTSTR | IN | Points to a null-terminated string containing the name of the batch script file to process. |
| BatchScriptProgressHandlerProc | TStringProgressHandlerProc | IN | A callback function to handle notifications of the progress of batch script file execution. Pass `NULL` if not needed. |
| StaticsProgressHandlerProc | TStaticsProgressHandlerProc | IN | A callback function to handle progress notifications during static calculations. Pass `NULL` if not needed. |
| DynamicsProgressHandlerProc | TDynamicsProgressHandlerProc | IN | A callback function to handle progress notifications during simulations. Pass `NULL` if not needed. |
| lpRunSimulationParameters | const TRunSimulationParameters* | IN | Points to a structure holding parameters relating to simulation auto save. If `NULL` is passed then simulation auto save is disabled. **Note:** The `AutoSaveFileName` member of this structure is ignored because it is redundant. The batch script command `Run` specifies the name of the output file and it is this file name which is used when auto save is enabled. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function does not return a value. Status is returned via lpStatus. |

## Notes
- **Unicode**: The Unicode function name is `C_ProcessBatchScriptW` and the ANSI function name is `C_ProcessBatchScriptA`.

## See Also
- [[C_CalculateStatics.md]] — run a statics calculation
- [[C_RunSimulation2.md]] — run a simulation with auto-save
- [[StringProgressHandlerProc.md]] — callback type for batch script progress
- [[StaticsProgressHandlerProc.md]] — callback type for statics progress
- [[DynamicsProgressHandlerProc.md]] — callback type for dynamics progress
- [[TRunSimulationParameters.md]] — simulation parameters structure
