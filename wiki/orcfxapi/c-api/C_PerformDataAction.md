---
title: "C_PerformDataAction"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_PerformDataAction(TOrcFxAPIHandle ObjectHandle, LPCTSTR lpDataName, int Index, int Action, void *lpValue, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_PerformDataAction.htm"
source_hash: "e9976121dbdfd82fe1d9f2f0311a5fe93f49ccf3.html"
topics: [data, variation-model, restart-analysis, default, changed]
related_functions: ["C_DataRequiresIndex.md"]
---
# C_PerformDataAction

## Signature
```c
void C_PerformDataAction(
    TOrcFxAPIHandle ObjectHandle,
    LPCTSTR lpDataName,
    int Index,
    int Action,
    void *lpValue,
    int *lpStatus
);
```

## Description
`C_PerformDataAction` is used to query and modify the state of data. It can be used to perform the following tasks, as specified by the `Action` parameter:

1. `daIsDefault`: check if the current value is equal to the default value.
2. `daHasChanged`: check if the current value has changed from the value in the parent model or has been explicitly marked as changed.
3. `daIsMarkedAsChanged`: check if the current value has been explicitly marked as changed.
4. `daSetToDefault`: set the data to its default value.
5. `daSetToOriginalValue`: set the data to the value in the parent model.
6. `daMarkAsChanged`: explicitly mark the data as being changed.

The `daIsDefault` and `daSetToDefault` actions are available for all model types. The other actions are only available for variation model and restart analysis model types, for objects whose data changes are being tracked. In particular, newly added objects in a child model do not have data changes tracked.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object which owns the data. |
| lpDataName | LPCTSTR | IN | Points to a null-terminated string containing the name of the data item. This is the same name as used in OrcaFlex script files. To find what the name is for a particular data item you should select the data item on the OrcaFlex data form and press F7. |
| Index | int | IN | If the data item is part of a table then this is the row number of the table. The first row in the table is **always** 1. If the data item is not part of a table then this parameter is ignored. You can use `C_DataRequiresIndex` to determine whether or not an index is required. |
| Action | int | IN | One of the following constants which are defined in `OrcFxAPI.h`: `daIsDefault`, `daHasChanged`, `daIsMarkedAsChanged`, `daSetToDefault`, `daSetToOriginalValue`, `daMarkAsChanged`. |
| lpValue | void* | IN/OUT | For `daIsDefault`, `daHasChanged` and `daIsMarkedAsChanged` pass a pointer to a `BOOL` variable in which the requested value will be returned. For `daSetToDefault` and `daSetToOriginalValue` this parameter is ignored. For `daMarkAsChanged` pass a pointer to a `BOOL` variable. A true value explicitly marks the data as having been changed. A false value removes that marking. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function does not return a value. Status is returned via lpStatus. |

## Notes
- **Unicode**: The Unicode function name is `C_PerformDataActionW` and the ANSI function name is `C_PerformDataActionA`.

## See Also
- [[C_DataRequiresIndex.md]] — check if a data name requires an index
