---
title: "C_GetFileCreatorVersion"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "int C_GetFileCreatorVersion(LPCTSTR lpFileName, LPTSTR lpVersion, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetFileCreatorVersion.htm"
source_hash: "d7077e4646be4982593ea47306309a648fdb0011.html"
topics: [c-api, file, version]
related_functions: ["C_GetDLLVersion.md"]
---
# C_GetFileCreatorVersion

## Signature
```c
int C_GetFileCreatorVersion(
    LPCTSTR lpFileName,
    LPTSTR lpVersion,
    int *lpStatus
);
```

## Description
Call `C_GetFileCreatorVersion` to find out which version of OrcaFlex wrote a data file or simulation file. The file of interest is specified by the `lpFileName` parameter and the version is returned as a string in `lpVersion`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| lpFileName | LPCTSTR | IN | Points to a null-terminated string containing the name of a data file or simulation file. |
| lpVersion | LPTSTR | OUT | Points to a block of memory to receive the version string. The block of memory must be large enough for the version string. To find out how much memory to allocate call `C_GetFileCreatorVersion` passing `NULL` as the `lpVersion` parameter and use the return value to determine how much memory to allocate. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| int | The length of the version string (including the null-terminating character). If `lpVersion` is `NULL`, this value can be used to allocate a properly sized buffer. |

## Notes
The Unicode function name is `C_GetFileCreatorVersionW` and the ANSI function name is `C_GetFileCreatorVersionA`.

## See Also
- [[C_GetDLLVersion.md]] -- returns the DLL version
