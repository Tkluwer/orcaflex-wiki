---
title: "C_GetVarID"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetVarID(TOrcFxAPIHandle ObjectHandle, LPCTSTR lpVarName, int *lpVarID, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetVarID.htm"
source_hash: "cbefda5ea72e531fbaa94cc3fee4daaac47cae24.html"
topics: [c-api, results, variable-id]
related_functions: ["C_GetRangeGraph4.md", "C_GetRangeGraphNumOfPoints3.md", "C_GetTimeHistory2.md", "C_OpenLinkedStatistics2.md", "C_QueryLinkedStatistics.md"]
---
# C_GetVarID

## Signature
```c
void C_GetVarID(
    TOrcFxAPIHandle ObjectHandle,
    LPCTSTR lpVarName,
    int *lpVarID,
    int *lpStatus
);
```

## Description
Call `C_GetVarID` to obtain the `VarID` parameters used by [[C_GetRangeGraph4.md]], [[C_GetRangeGraphNumOfPoints3.md]], [[C_GetTimeHistory2.md]], [[C_OpenLinkedStatistics2.md]], and [[C_QueryLinkedStatistics.md]].

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object for which you want results. |
| lpVarName | LPCTSTR | IN | Points to a null-terminated string containing the name of the variable for which you require results. You should set this to the variable name as displayed on the Orcaflex results form. |
| lpVarID | int* | OUT | Points to a variable in which the `VarID` for the given variable name will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The variable ID is returned via `lpVarID`, and status via `lpStatus`. |

## Unicode and ANSI
The Unicode function name is `C_GetVarIDW` and the ANSI function name is `C_GetVarIDA`.

## See Also
- [[C_GetRangeGraph4.md]] -- extracts range graph (uses VarID)
- [[C_GetRangeGraphNumOfPoints3.md]] -- gets number of range graph points (uses VarID)
- [[C_GetTimeHistory2.md]] -- extracts time history (uses VarID)
- [[C_OpenLinkedStatistics2.md]] -- opens linked statistics (uses VarID)
- [[C_QueryLinkedStatistics.md]] -- queries linked statistics (uses VarID)
