---
title: "C_SavePanelMesh"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SavePanelMesh(int PanelCount, TPanel *lpPanels, int Format, void *lpHeader, LPCTSTR lpFileName, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SavePanelMesh.htm"
source_hash: "7d72817b506bc5a42de50b8cc829f221a8840310.html"
topics: [save, panel-mesh, file-output, wamit, gdf]
related_functions: ["C_SavePanelMeshMem.md", "C_CreatePanelMesh2.md", "TWamitGdfHeader.md", "TPanel.md"]
---
# C_SavePanelMesh

## Signature
```c
void C_SavePanelMesh(
    int PanelCount,
    TPanel *lpPanels,
    int Format,
    void *lpHeader,
    LPCTSTR lpFileName,
    int *lpStatus
);
```

## Description
Call `C_SavePanelMesh` to save a panel mesh file.

**Unicode/ANSI**: The Unicode function name is `C_SavePanelMeshW` and the ANSI function name is `C_SavePanelMeshA`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| PanelCount | int | IN | The number of panels to be exported, $N$. |
| lpPanels | TPanel* | IN | Points to an array of length $N$ which contains the panels to be saved. |
| Format | int | IN | The panel mesh file format. The only supported format is `mfWamitGdf`. |
| lpHeader | void* | IN | Points to a structure containing additional information to be written to the file alongside the panels. Because WAMIT GDF is the only supported format, this parameter must be a pointer to a `TWamitGdfHeader` structure. |
| lpFileName | LPCTSTR | IN | Points to a null-terminated string containing the name of the file to be saved. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[TWamitGdfHeader.md]] -- WAMIT GDF header struct
- [[TPanel.md]] -- panel struct
- [[C_CreatePanelMesh2.md]] -- create a panel mesh
- [[C_SavePanelMeshMem.md]] -- save panel mesh to memory
