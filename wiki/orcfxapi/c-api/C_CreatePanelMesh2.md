---
title: "C_CreatePanelMesh2"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_CreatePanelMesh2(LPCTSTR lpFileName, const TPanelMeshImportOptions *lpOptions, TOrcFxAPIHandle *lpPanelMeshHandle, int *lpPanelCount, int *lpSymmetry, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_CreatePanelMesh2.htm"
source_hash: "57374d997c85b9ec824b8e394ecc15780967c441.html"
topics: ["general", "panelmesh", "import"]
related_functions: ["C_DestroyPanelMesh.md", "C_GetPanels.md", "C_SavePanelMesh.md", "C_SavePanelMeshMem.md"]
---
# C_CreatePanelMesh2

## Signature
```c
void C_CreatePanelMesh2(
    LPCTSTR lpFileName,
    const TPanelMeshImportOptions *lpOptions,
    TOrcFxAPIHandle *lpPanelMeshHandle,
    int *lpPanelCount,
    int *lpSymmetry,
    int *lpStatus
);
```

## Description
Call `C_CreatePanelMesh2` to import a panel mesh file. This is the recommended function; `C_CreatePanelMesh` has been superseded.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| lpFileName | LPCTSTR | IN | Points to a null-terminated string containing the name of the panel mesh file to load. |
| lpOptions | const TPanelMeshImportOptions* | IN | Points to a structure holding the options for import. See `TPanelMeshImportOptions` for details. |
| lpPanelMeshHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which the panel mesh handle will be returned. |
| lpPanelCount | int* | OUT | Points to a variable in which the number of panels will be returned. |
| lpSymmetry | int* | OUT | Points to a variable in which the symmetry of the imported mesh will be returned. The symmetry is one of: `msNone`, `msXZ`, `msYZ`, `msXZYZ`. Symmetry is not defined for `mfWamitFdf`, `mfNemohDat`, `mfSesamFem`, `mfGmshMsh` and `mfWavefrontObj` format meshes and a value of `msNone` is returned in these cases. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[../structs/TPanelMeshImportOptions.md]] -- import options structure
- [[C_DestroyPanelMesh.md]] -- destroys a panel mesh
- [[C_GetPanels.md]] -- retrieves panel data
- [[C_SavePanelMesh.md]] -- saves a panel mesh to file
- [[C_SavePanelMeshMem.md]] -- saves a panel mesh to memory
