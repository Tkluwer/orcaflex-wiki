---
title: "C_ObjectCalled"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_ObjectCalled(TOrcFxAPIHandle ModelHandle, LPCTSTR lpObjectName, TObjectInfo *lpObjectInfo, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_ObjectCalled.htm"
source_hash: "1c30e640f3a6ebccb7f09a1074dbd0dfb99642ac.html"
topics: [object, handle, lookup, model]
related_functions: ["TObjectInfo.md"]
---
# C_ObjectCalled

## Signature
```c
void C_ObjectCalled(
    TOrcFxAPIHandle ModelHandle,
    LPCTSTR lpObjectName,
    TObjectInfo *lpObjectInfo,
    int *lpStatus
);
```

## Description
Call `C_ObjectCalled` to find the object handle and object type of a named object.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model which contains the named object. |
| lpObjectName | LPCTSTR | IN | Points to a null-terminated string containing the name of the object. To find the handle of the **General** object use `"General"` and to find the handle of the **environment** object use `"Environment"`. |
| lpObjectInfo | TObjectInfo* | OUT | Points to a `TObjectInfo` data structure in which the object handle, object type (and the object name) are returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function does not return a value. Status is returned via lpStatus. |

## Notes
- **Unicode**: The Unicode function name is `C_ObjectCalledW` and the ANSI function name is `C_ObjectCalledA`.

## See Also
- [[TObjectInfo.md]] — structure containing object handle, type, and name
