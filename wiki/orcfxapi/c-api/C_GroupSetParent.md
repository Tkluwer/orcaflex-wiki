---
title: "C_GroupSetParent"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GroupSetParent(TOrcFxAPIHandle ObjectHandle, TOrcFxAPIHandle ParentObjectHandle, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GroupSetParent.htm"
source_hash: "3be7b26e1158611aa288ce6cb8a7255254d8676d.html"
topics: [c-api, general, group-structure]
related_functions: ["C_GroupGetFirstChild.md", "C_GroupGetNextSibling.md", "C_GroupGetParent.md", "C_GroupGetPrevSibling.md", "C_GroupMoveAfter.md", "C_GroupMoveBefore.md"]
---
# C_GroupSetParent

## Signature
```c
void C_GroupSetParent(
    TOrcFxAPIHandle ObjectHandle,
    TOrcFxAPIHandle ParentObjectHandle,
    int *lpStatus
);
```

## Description

`C_GroupSetParent` sets the parent of an object in the model's group structure.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object. This must be an object from the user-defined part of the group structure. That is an object that is not part of the _Shared Data_ branch. |
| ParentObjectHandle | TOrcFxAPIHandle | IN | The handle of the new parent object. To place an object at the top level, pass a value of `NULL`. Otherwise the parent must be a user-defined browser group object. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Status is returned via `lpStatus`. |

## Notes
- Pass `NULL` as `ParentObjectHandle` to place the object at the top level of the group structure.
- If a non-NULL parent is specified, it must be a user-defined browser group object.
- The `ObjectHandle` must be from the user-defined part of the group structure (not the _Shared Data_ branch).

## See Also
- [[C_GroupGetFirstChild.md]] -- get the first child of an object
- [[C_GroupGetNextSibling.md]] -- get the next sibling of an object
- [[C_GroupGetParent.md]] -- get the parent of an object
- [[C_GroupGetPrevSibling.md]] -- get the previous sibling of an object
- [[C_GroupMoveAfter.md]] -- move an object after another
- [[C_GroupMoveBefore.md]] -- move an object before another
