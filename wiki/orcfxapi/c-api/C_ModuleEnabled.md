---
title: "C_ModuleEnabled"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "BOOL C_ModuleEnabled(TOrcFxAPIHandle ModelHandle, int Module, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_ModuleEnabled.htm"
source_hash: "7ce941385f35c242d6fb2bd2da1fead175fbcfd9.html"
topics: [module, licensing, calculation]
related_functions: ["C_DisableModule.md"]
---
# C_ModuleEnabled

## Signature
```c
BOOL C_ModuleEnabled(
    TOrcFxAPIHandle ModelHandle,
    int Module,
    int *lpStatus
);
```

## Description
Call `C_ModuleEnabled` to determine whether optional OrcaFlex calculation modules are available. For more details see `C_DisableModule`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| Module | int | IN | Identifies the calculation module. This can be one of the module constants defined in `OrcFxAPI.h`. For example, to check the availability of the dynamics module pass `moduleDynamics` for this parameter. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| BOOL | `TRUE` if the module is enabled, otherwise `FALSE`. |

## See Also
- [[C_DisableModule.md]] — disable an optional calculation module
