---
title: "C_DisableModule"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_DisableModule(int Module, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_DisableModule.htm"
source_hash: "6b4271bc8989b7123f362c33fbe7d3fcd57e6dbc.html"
topics: ["general", "module", "licensing", "deprecated"]
related_functions: ["C_CreateModel.md", "C_CreateModel2.md", "C_ModuleEnabled.md", "C_SetLibraryPolicy.md"]
---
# C_DisableModule

## Signature
```c
void C_DisableModule(
    int Module,
    int *lpStatus
);
```

## Description
This function has now been superseded by `C_SetLibraryPolicy`.

Call `C_DisableModule` to disable optional OrcaFlex calculation modules. By default the API will enable as many calculation modules as it can. The availability of calculation modules is controlled by the OrcaFlex dongle.

The function must be called before your first call to `C_CreateModel` or `C_CreateModel2` -- otherwise it will have no effect. The function can be called repeatedly to disable more than one module.

For example you may have 2 OrcaFlex licences on a single dongle, one with just the statics module and the other with both statics and dynamics modules. If you are using the API for just static functions then it is better to disable dynamics when using the API. Doing this allows another user to use the dynamics module licence.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| Module | int | IN | Identifies the calculation module to be disabled. This can be one of the module constants defined in `OrcFxAPI.h`. For example, to disable the dynamics module pass `moduleDynamics` for this parameter. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## Notes
The function must be called before your first call to `C_CreateModel` or `C_CreateModel2` -- otherwise it will have no effect.

## See Also
- [[C_CreateModel.md]] -- creates a model
- [[C_CreateModel2.md]] -- creates a model with additional parameters
- [[C_ModuleEnabled.md]] -- queries whether a module is enabled
- [[C_SetLibraryPolicy.md]] -- preferred function for module policy
