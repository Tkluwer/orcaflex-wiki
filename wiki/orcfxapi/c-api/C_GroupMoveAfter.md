---
title: "C_GroupMoveAfter"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GroupMoveAfter(TOrcFxAPIHandle ObjectHandle, TOrcFxAPIHandle TargetObjectHandle, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GroupMoveAfter.htm"
source_hash: "7fa32a3b0f68863b6462a105443ca1573e10b7bb.html"
topics: [c-api, general, group-structure]
related_functions: ["C_GroupGetFirstChild.md", "C_GroupGetNextSibling.md", "C_GroupGetParent.md", "C_GroupGetPrevSibling.md", "C_GroupMoveBefore.md", "C_GroupSetParent.md"]
---
# C_GroupMoveAfter

## Signature
```c
void C_GroupMoveAfter(
    TOrcFxAPIHandle ObjectHandle,
    TOrcFxAPIHandle TargetObjectHandle,
    int *lpStatus
);
```

## Description

`C_GroupMoveAfter` moves an object in the model's group structure to be at the same level, and immediately after, the specified target object.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object. This must be an object from the user-defined part of the group structure. That is an object that is not part of the _Shared Data_ branch. |
| TargetObjectHandle | TOrcFxAPIHandle | IN | The handle of the target object. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Status is returned via `lpStatus`. |

## Notes
- After this call, `ObjectHandle` will be at the same level as `TargetObjectHandle` and will appear immediately after it in the group structure.

## See Also
- [[C_GroupGetFirstChild.md]] -- get the first child of an object
- [[C_GroupGetNextSibling.md]] -- get the next sibling of an object
- [[C_GroupGetParent.md]] -- get the parent of an object
- [[C_GroupGetPrevSibling.md]] -- get the previous sibling of an object
- [[C_GroupMoveBefore.md]] -- move an object before another
- [[C_GroupSetParent.md]] -- set the parent of an object
