---
title: "C_SaveExternalProgramFile"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SaveExternalProgramFile(TOrcFxAPIHandle ObjectHandle, int FileType, void *lpParameters, LPCTSTR lpFileName, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SaveExternalProgramFile.htm"
source_hash: "4e247397863346670f45dcc26d38f9c3f7eb2603.html"
topics: [save, external-program, shear7, viva, file-output]
related_functions: ["TShear7MdsFileParameters.md", "TVIVAModesFilesParameters.md"]
---
# C_SaveExternalProgramFile

## Signature
```c
void C_SaveExternalProgramFile(
    TOrcFxAPIHandle ObjectHandle,
    int FileType,
    void *lpParameters,
    LPCTSTR lpFileName,
    int *lpStatus
);
```

## Description
Call `C_SaveExternalProgramFile` to save a Shear7 input file or a Shear7 output file.

**Unicode/ANSI**: The Unicode function name is `C_SaveExternalProgramFileW` and the ANSI function name is `C_SaveExternalProgramFileA`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object. |
| FileType | int | IN | Identifies the file type to be saved. This can be one of the following constants defined in `OrcFxAPI.h`: `eftShear7dat`, `eftShear7mds`, `eftShear7out`, `eftShear7plt`, `eftShear7anm`, `eftShear7dmg`, `eftShear7fat`, `eftShear7str`, `eftShear7curv`, `eftShear7zetahyst`, `eftShear7sth`, `eftShear7dth`, `eftShear7cth`, `eftShear7out1`, `eftShear7out2`, `eftShear7allOutput`, `eftVIVAInput`, `eftVIVAOutput`, `eftVIVAModes`. |
| lpParameters | void* | IN | If `FileType` is `eftShear7mds` this should point to a `TShear7MdsFileParameters` structure. If `NULL` is passed then all transverse modes will be included (equivalent to `FirstMode=-1`, `LastMode=-1`, `IncludeCoupledObjects=FALSE`). If `FileType` is `eftVIVAModes` this should point to a `TVIVAModesFilesParameters` structure. If `NULL` is passed then all transverse modes will be included. For all other values of `FileType` this parameter is ignored and `NULL` should be passed. |
| lpFileName | LPCTSTR | IN | Points to a null-terminated string containing the name of the file to be saved. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[TShear7MdsFileParameters.md]] -- parameters for Shear7 .mds files
- [[TVIVAModesFilesParameters.md]] -- parameters for VIVA modes files
