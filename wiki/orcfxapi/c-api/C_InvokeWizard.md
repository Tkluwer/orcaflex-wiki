---
title: "C_InvokeWizard"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_InvokeWizard(TOrcFxAPIHandle ObjectHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_InvokeWizard.htm"
source_hash: "d4bc0614cf221990c1ea3ad527e11b02b75beb67.html"
topics: [wizard, line-type, plasticity, bending-stiffness, calculation]
related_functions: ["C_SetDataDouble.md", "C_SetDataString.md"]
---
# C_InvokeWizard

## Signature
```c
void C_InvokeWizard(
    TOrcFxAPIHandle ObjectHandle,
    int *lpStatus
);
```

## Description
`C_InvokeWizard` can be used to:

1. Set data for a line type using the OrcaFlex line type wizard feature.
2. Set data for a bending stiffness variable data source using the OrcaFlex plasticity wizard feature.

The input data for the wizard should first be set using calls to `C_SetDataDouble`, `C_SetDataString` etc. Once this has been done then `C_InvokeWizard` can be called. The call to `C_InvokeWizard` does not modify the data in the event of an error.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the line type or bending stiffness variable data source. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function does not return a value. Status is returned via lpStatus. |

## See Also
- [[C_SetDataDouble.md]] — set double data before invoking the wizard
- [[C_SetDataString.md]] — set string data before invoking the wizard
