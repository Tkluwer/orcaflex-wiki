---
title: "C_GetVariableDataType"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetVariableDataType(TOrcFxAPIHandle ObjectHandle, LPCTSTR lpDataName, int Index, int *lpDataType, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetVariableDataType.htm"
source_hash: "cd3702326148dcaf7c422cce92a7ed8cc84998e0.html"
topics: [c-api, data, variable-data]
related_functions: ["C_GetDataType.md", "C_GetDataDouble.md", "C_GetDataString.md"]
---
# C_GetVariableDataType

## Signature
```c
void C_GetVariableDataType(
    TOrcFxAPIHandle ObjectHandle,
    LPCTSTR lpDataName,
    int Index,
    int *lpDataType,
    int *lpStatus
);
```

## Description
Call `C_GetVariableDataType` to determine whether a variable data item is currently a constant value or is currently variable. You should only call this function if a call to [[C_GetDataType.md]] returns `dtVariable`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object which owns the data. |
| lpDataName | LPCTSTR | IN | Points to a null-terminated string containing the name of the data item. This is the same name as used in OrcaFlex script files. To find what the name is for a particular data item you should select the data item on the OrcaFlex data form and press F7. |
| Index | int | IN | If the data item is part of a table then this is the row number of the table. The first row in the table is **always** 1. If the data item is not part of a table then this parameter is ignored. You can use [[C_DataRequiresIndex.md]] to determine whether or not an index is required. |
| lpDataType | int* | OUT | Points to a variable which receives the data type. Can be one of the following values: `dtDouble` which means the data item is a constant value and you should call [[C_GetDataDouble.md]] to get this value; `dtString` which means the data item is a variable value and you should call [[C_GetDataString.md]] to get the name of the variable parameter which specifies the data. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The data type is returned via `lpDataType`, and status via `lpStatus`. |

## Unicode and ANSI
The Unicode function name is `C_GetVariableDataTypeW` and the ANSI function name is `C_GetVariableDataTypeA`.

## See Also
- [[C_GetDataDouble.md]] -- gets a constant floating point data item
- [[C_GetDataString.md]] -- gets a string data item (used for variable data names)
- [[C_GetDataType.md]] -- gets the overall data type (call first to check for dtVariable)
