---
title: "C_InvokeLineSetupWizard"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_InvokeLineSetupWizard(TOrcFxAPIHandle ModelHandle, TStaticsProgressHandlerProc StaticsProgressHandlerProc, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_InvokeLineSetupWizard.htm"
source_hash: "f4550489bd7e5d753c2a5b6adc0c3171880a6987.html"
topics: [wizard, line-setup, calculation]
related_functions: ["C_SetDataDouble.md", "C_SetDataString.md", "StaticsProgressHandlerProc.md"]
---
# C_InvokeLineSetupWizard

## Signature
```c
void C_InvokeLineSetupWizard(
    TOrcFxAPIHandle ModelHandle,
    TStaticsProgressHandlerProc StaticsProgressHandlerProc,
    int *lpStatus
);
```

## Description
`C_InvokeLineSetupWizard` is used to invoke the OrcaFlex line setup wizard functionality.

The input data for the wizard should first be set using calls to `C_SetDataDouble`, `C_SetDataString` etc. Once this has been done then `C_InvokeLineSetupWizard` can be called.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| StaticsProgressHandlerProc | TStaticsProgressHandlerProc | IN | A callback function to handle progress notifications. If you do not want to receive progress notification pass `NULL`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function does not return a value. Status is returned via lpStatus. |

## Notes
- **Unicode**: The Unicode function name is `C_InvokeLineSetupWizardW` and the ANSI function name is `C_InvokeLineSetupWizardA`.

## See Also
- [[C_SetDataDouble.md]] — set double data before invoking the wizard
- [[C_SetDataString.md]] — set string data before invoking the wizard
- [[StaticsProgressHandlerProc.md]] — callback type for statics progress notifications
