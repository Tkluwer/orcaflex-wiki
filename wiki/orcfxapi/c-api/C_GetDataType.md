---
title: "C_GetDataType"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetDataType(TOrcFxAPIHandle ObjectHandle, LPCTSTR lpDataName, int *lpDataType, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetDataType.htm"
source_hash: "1849a77abb573280d78b09b3c3ee22283efc4c06.html"
topics: [c-api, data-access, data-type, introspection]
related_functions: ["C_GetDataDouble.md", "C_GetDataInteger.md", "C_GetDataString.md", "C_GetVariableDataType.md", "C_SetDataDouble.md", "C_SetDataInteger.md", "C_SetDataString.md"]
---
# C_GetDataType

## Signature
```c
void C_GetDataType(
    TOrcFxAPIHandle ObjectHandle,
    LPCTSTR lpDataName,
    int *lpDataType,
    int *lpStatus
);
```

## Description
There are 6 functions for getting and setting data: `C_GetDataDouble`, `C_GetDataInteger`, `C_GetDataString`, `C_SetDataDouble`, `C_SetDataInteger` and `C_SetDataString`. In order to know which to call you must first call `C_GetDataType`. The value returned in `DataType` determines which of these functions to call.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object which owns the data. |
| lpDataName | LPCTSTR | IN | Points to a null-terminated string containing the name of the data item. This is the same name as used in OrcaFlex script files. |
| lpDataType | int* | OUT | Points to a variable which receives the data type. Can be one of the following values: `dtDouble` -- floating point, use `C_GetDataDouble`/`C_SetDataDouble`; `dtInteger` -- integer, use `C_GetDataInteger`/`C_SetDataInteger`; `dtIntegerIndex` -- 1-based integer index, use `C_GetDataInteger`/`C_SetDataInteger` (first list item always has index 1); `dtBoolean` -- boolean (false=0, true=non-zero), use `C_GetDataInteger`/`C_SetDataInteger`; `dtString` -- string, use `C_GetDataString`/`C_SetDataString`; `dtVariable` -- variable data type, call `C_GetVariableDataType` to determine whether to use `C_GetDataDouble`/`C_GetDataString` for getting, or `C_SetDataDouble` for constants / `C_SetDataString` for variable values. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The data type is returned via `lpDataType`, and status via `lpStatus`. |

## Notes
For backwards compatibility reasons the `dtBoolean` data type is only returned if the `EnableBooleanDataType` policy has been activated via `C_SetLibraryPolicy`. If this policy is not activated then boolean data is treated as being of `dtString` type with possible values `Yes` and `No`.

The Unicode function name is `C_GetDataTypeW` and the ANSI function name is `C_GetDataTypeA`.

## See Also
- [[C_GetDataDouble.md]] -- gets a floating point data item
- [[C_GetDataInteger.md]] -- gets an integer data item
- [[C_GetDataString.md]] -- gets a string data item
- [[C_GetVariableDataType.md]] -- determines the data type of a variable data item
