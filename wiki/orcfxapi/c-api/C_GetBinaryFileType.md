---
title: "C_GetBinaryFileType"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetBinaryFileType(LPCTSTR lpFileName, int *lpFileType, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetBinaryFileType.htm"
source_hash: "3acf13bf8ce9d1e0dc1a419b15b9c5a871c6066b.html"
topics: [c-api, file, binary, simulation-file, data-file]
related_functions: []
---
# C_GetBinaryFileType

## Signature
```c
void C_GetBinaryFileType(
    LPCTSTR lpFileName,
    int *lpFileType,
    int *lpStatus
);
```

## Description
Call `C_GetBinaryFileType` to find more information about the contents of a data or simulation file. Typically this function is called to distinguish between static state simulation files and dynamic simulation files which both commonly use the same `.sim` file extension.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| lpFileName | LPCTSTR | IN | Points to a null-terminated string containing the name of a data file or simulation file. |
| lpFileType | int* | OUT | Points to a variable in which the file type will be returned. This will be one of the following constants which are defined in `OrcFxAPI.h`: `ftDataFile` (1), `ftStaticStateSimulationFile` (2), `ftDynamicSimulationFile` (3). |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Status is returned via `lpStatus`. |

## Notes
The Unicode function name is `C_GetBinaryFileTypeW` and the ANSI function name is `C_GetBinaryFileTypeA`.

## See Also
- (No closely related setter or complementary function.)
