---
title: "C_CreatePanelMesh"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_CreatePanelMesh(LPCTSTR lpFileName, int Format, double Scale, TOrcFxAPIHandle *lpPanelMeshHandle, int *lpPanelCount, int *lpSymmetry, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_CreatePanelMesh.htm"
source_hash: "a357331a0645f171e22d9f0cd5e258de276b38c1.html"
topics: ["general", "panelmesh", "import"]
related_functions: ["C_CreatePanelMesh2.md", "C_DestroyPanelMesh.md", "C_GetPanels.md"]
---
# C_CreatePanelMesh

## Signature
```c
void C_CreatePanelMesh(
    LPCTSTR lpFileName,
    int Format,
    double Scale,
    TOrcFxAPIHandle *lpPanelMeshHandle,
    int *lpPanelCount,
    int *lpSymmetry,
    int *lpStatus
);
```

## Description
`C_CreatePanelMesh` has been superseded by `C_CreatePanelMesh2`. We recommend that any new code you write uses `C_CreatePanelMesh2`.

Call `C_CreatePanelMesh` to import a panel mesh file.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| lpFileName | LPCTSTR | IN | Points to a null-terminated string containing the name of the panel mesh file to load. |
| Format | int | IN | The panel mesh file format. Can be one of: `mfWamitGdf`, `mfWamitFdf`, `mfWamitCsf`, `mfNemohDat`, `mfHydrostarHst`, `mfAqwaDat`, `mfSesamFem`, `mfGmshMsh`, `mfWavefrontObj`. |
| Scale | double | IN | The imported vertices are scaled by this value on import. This is useful when you wish to convert between different length units. Pass 1 to import the mesh without scaling. |
| lpPanelMeshHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which the panel mesh handle will be returned. |
| lpPanelCount | int* | OUT | Points to a variable in which the number of panels will be returned. |
| lpSymmetry | int* | OUT | Points to a variable in which the symmetry of the imported mesh will be returned. The symmetry is one of: `msNone`, `msXZ`, `msYZ`, `msXZYZ`. Symmetry is not defined for `mfWamitFdf`, `mfNemohDat`, `mfSesamFem`, `mfGmshMsh` and `mfWavefrontObj` format meshes and a value of `msNone` is returned in these cases. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_CreatePanelMesh2.md]] -- preferred function for importing panel meshes
- [[C_DestroyPanelMesh.md]] -- destroys a panel mesh
- [[C_GetPanels.md]] -- retrieves panel data
