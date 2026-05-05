---
title: "C_GroupGetParent"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GroupGetParent(TOrcFxAPIHandle ObjectHandle, TOrcFxAPIHandle *lpParentObjectHandle, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GroupGetParent.htm"
source_hash: "5a38e81c805712b3e331091d27dea85150f97ff3.html"
topics: [c-api, general, group-structure]
related_functions: ["C_GroupGetFirstChild.md", "C_GroupGetNextSibling.md", "C_GroupGetPrevSibling.md", "C_GroupMoveAfter.md", "C_GroupMoveBefore.md", "C_GroupSetParent.md"]
---
# C_GroupGetParent

## Signature
```c
void C_GroupGetParent(
    TOrcFxAPIHandle ObjectHandle,
    TOrcFxAPIHandle *lpParentObjectHandle,
    int *lpStatus
);
```

## Description

`C_GroupGetParent` retrieves the parent of an object in the model's group structure.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object. This must be an object from the user-defined part of the group structure. That is an object that is not part of the _Shared Data_ branch. |
| lpParentObjectHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which the parent object handle will be returned. If the object is at the top level a value of `NULL` is returned. Otherwise the parent will be a user-defined browser group object. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The parent object handle is returned via `lpParentObjectHandle`, and status via `lpStatus`. |

## Notes
- If the object is at the top level of the model's group structure, `lpParentObjectHandle` will be `NULL`.
- If the object has a parent, the parent will always be a user-defined browser group object.
- The `ObjectHandle` must be from the user-defined part of the group structure (not the _Shared Data_ branch).

## See Also
- [[C_GroupGetFirstChild.md]] -- get the first child of an object
- [[C_GroupGetNextSibling.md]] -- get the next sibling of an object
- [[C_GroupGetPrevSibling.md]] -- get the previous sibling of an object
- [[C_GroupMoveAfter.md]] -- move an object after another
- [[C_GroupMoveBefore.md]] -- move an object before another
- [[C_GroupSetParent.md]] -- set the parent of an object
