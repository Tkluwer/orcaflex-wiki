---
title: "C_GetPanels"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetPanels(TOrcFxAPIHandle PanelMeshHandle, TPanel *lpPanels, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetPanels.htm"
source_hash: "78fe14a60e013bbc67a7622791e99f6199166de1.html"
topics: [c-api, panels, mesh]
related_functions: ["C_CreatePanelMesh.md", "C_DestroyPanelMesh.md"]
---
# C_GetPanels

## Signature
```c
void C_GetPanels(
    TOrcFxAPIHandle PanelMeshHandle,
    TPanel *lpPanels,
    int *lpStatus
);
```

## Description
Call `C_GetPanels` to obtain an array of panels imported from a panel mesh file.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| PanelMeshHandle | TOrcFxAPIHandle | IN | The panel mesh handle returned by a successful call to `C_CreatePanelMesh`. |
| lpPanels | TPanel* | OUT | Points to an array of length N, where N is the number of panels returned by the call to `C_CreatePanelMesh`. The function populates this array with the imported panels. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Panels are returned via `lpPanels`, and status via `lpStatus`. |

## See Also
- [[C_CreatePanelMesh.md]] -- creates a panel mesh from a file
- [[C_DestroyPanelMesh.md]] -- destroys a panel mesh
- [[TPanel.md]] -- structure representing a panel
