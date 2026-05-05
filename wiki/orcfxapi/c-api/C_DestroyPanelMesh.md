---
title: "C_DestroyPanelMesh"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_DestroyPanelMesh(TOrcFxAPIHandle PanelMeshHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_DestroyPanelMesh.htm"
source_hash: "3af092584fa1feb00063c8707400781e720f5904.html"
topics: ["general", "panelmesh", "destroy"]
related_functions: ["C_CreatePanelMesh.md", "C_GetPanels.md"]
---
# C_DestroyPanelMesh

## Signature
```c
void C_DestroyPanelMesh(
    TOrcFxAPIHandle PanelMeshHandle,
    int *lpStatus
);
```

## Description
Call `C_DestroyPanelMesh` to tidy up memory allocated by a call to `C_CreatePanelMesh`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| PanelMeshHandle | TOrcFxAPIHandle | IN | The panel mesh handle returned by a successful call to `C_CreatePanelMesh`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_CreatePanelMesh.md]] -- imports a panel mesh
- [[C_GetPanels.md]] -- retrieves panel data
