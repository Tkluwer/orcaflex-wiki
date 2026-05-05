---
title: "C_GetDLLVersion"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetDLLVersion(TDLLVersion *lpRequiredDLLVersion, TDLLVersion *lpDLLVersion, int *lpOK, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetDLLVersion.htm"
source_hash: "64c09fcea01df54c9137f210e055263ac38dd2a5.html"
topics: [c-api, version, dll]
related_functions: []
---
# C_GetDLLVersion

## Signature
```c
void C_GetDLLVersion(
    TDLLVersion *lpRequiredDLLVersion,
    TDLLVersion *lpDLLVersion,
    int *lpOK,
    int *lpStatus
);
```

## Description
`C_GetDLLVersion` returns the version of the DLL and compares this version against a user-specified version.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| lpRequiredDLLVersion | TDLLVersion* | IN | Points to the user-specified version. If you do not wish to perform a comparison, but merely wish to return the version of the DLL, then you should pass this parameter as `NULL`. |
| lpDLLVersion | TDLLVersion* | OUT | Points to a variable in which the DLL's version will be returned. |
| lpOK | int* | OUT | Points to a variable in which the result of the version comparison is returned. If the DLL version is the same as or more recent than the user-specified version then 1 is returned. Otherwise 0 is returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Version is returned via `lpDLLVersion`, comparison result via `lpOK`, and status via `lpStatus`. |

## Notes
The Unicode function name is `C_GetDLLVersionW` and the ANSI function name is `C_GetDLLVersionA`.

## See Also
- [[TDLLVersion.md]] -- structure containing version information
