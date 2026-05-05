---
title: "C_SaveModel3DViewMetafileToFile"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SaveModel3DViewMetafileToFile(TOrcFxAPIHandle ModelHandle, const TViewParameters *lpViewParameters, LPCTSTR lpFileName, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SaveModel3DViewMetafileToFile.htm"
source_hash: "db6a58cae1dd3cd57d321ce67f1018a7fc7cb804.html"
topics: [drawing, 3d-view, metafile, model, file-output]
related_functions: ["C_SaveModel3DViewMetafileMem.md", "C_GetDefaultViewParameters.md", "C_SetSimulationDrawTime.md", "TViewParameters.md"]
---
# C_SaveModel3DViewMetafileToFile

## Signature
```c
void C_SaveModel3DViewMetafileToFile(
    TOrcFxAPIHandle ModelHandle,
    const TViewParameters *lpViewParameters,
    LPCTSTR lpFileName,
    int *lpStatus
);
```

## Description
Call `C_SaveModel3DViewMetafileToFile` to save an enhanced metafile containing an OrcaFlex 3D view of the specified model to file.

The `C_SetSimulationDrawTime` function can be used to control the way this function behaves. It allows you to produce drawings of the OrcaFlex model at a number of different points of a simulation. See `C_SetSimulationDrawTime` for details.

**Unicode/ANSI**: The Unicode function name is `C_SaveModel3DViewMetafileToFileW` and the ANSI function name is `C_SaveModel3DViewMetafileToFileA`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpViewParameters | const TViewParameters* | IN | Points to a structure containing the view parameters. Before calling, set the `Size` member to `sizeof(TViewParameters)`. If `NULL`, default view parameters are used (same as returned by `C_GetDefaultViewParameters`). |
| lpFileName | LPCTSTR | IN | Points to a null-terminated string containing the name of the file to be saved. Note that existing files will be overwritten. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## Remarks
This function requires that the calling thread is DPI aware.

## See Also
- [[TViewParameters.md]] -- view parameters struct
- [[C_SaveModel3DViewMetafileMem.md]] -- save metafile to memory
- [[C_GetDefaultViewParameters.md]] -- get default view parameters
- [[C_GetSimulationDrawTime.md]] -- get the current draw time
- [[C_SetSimulationDrawTime.md]] -- set the simulation draw time
