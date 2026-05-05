---
title: "C_AssignWireFrameFromPanelMesh"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_AssignWireFrameFromPanelMesh(TOrcFxAPIHandle ObjectHandle, TOrcFxAPIHandle PanelMeshHandle, int Options, const TVector *lpImportOrigin, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_AssignWireFrameFromPanelMesh.htm"
source_hash: "8f3b905d16dd5b5202be17ade6880ffeb9291bc8.html"
topics: ["general", "wireframe", "panelmesh", "drawing"]
related_functions: ["C_CreatePanelMesh.md", "C_CreatePanelMesh2.md", "C_DestroyPanelMesh.md", "C_GetPanels.md"]
---
# C_AssignWireFrameFromPanelMesh

## Signature
```c
void C_AssignWireFrameFromPanelMesh(
    TOrcFxAPIHandle ObjectHandle,
    TOrcFxAPIHandle PanelMeshHandle,
    int Options,
    const TVector *lpImportOrigin,
    int *lpStatus
);
```

## Description
Call `C_AssignWireFrameFromPanelMesh` to set an object's wire frame drawing data based on an imported panel mesh. This function is only available for objects that have wire frame drawing data.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object which owns the wire frame drawing data. |
| PanelMeshHandle | TOrcFxAPIHandle | IN | The handle of a panel mesh object created by a call to `C_CreatePanelMesh` or `C_CreatePanelMesh2`. |
| Options | int | IN | Encodes two distinct options: symmetry and wire frame type. Use the `WireFrameFromPanelMeshOptions` macro to combine them. Symmetry values: `msNone`, `msXZ`, `msYZ`, `msXZYZ`. Wire frame type values: `wftEdges`, `wftPanels`. For instance to specify symmetry of `msXZ` and wire frame type of `wftPanels`, pass `WireFrameFromPanelMeshOptions(msXZ, wftPanels)`. |
| lpImportOrigin | const TVector* | IN | Points to a vector specifying the import origin. The import origin defines the location of the mesh file body origin, specified relative to the object body origin. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_CreatePanelMesh2.md]] -- creates a panel mesh
- [[C_DestroyPanelMesh.md]] -- destroys a panel mesh
- [[C_GetPanels.md]] -- retrieves panel data
