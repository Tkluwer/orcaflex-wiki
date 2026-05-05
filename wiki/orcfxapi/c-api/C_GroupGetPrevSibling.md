---
title: "C_GroupGetPrevSibling"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GroupGetPrevSibling(TOrcFxAPIHandle ObjectHandle, TOrcFxAPIHandle *lpSiblingObjectHandle, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GroupGetPrevSibling.htm"
source_hash: "a45017ebc465b1bf28ffbaf918bde787dfdd06b6.html"
topics: [c-api, general, group-structure]
related_functions: ["C_GroupGetFirstChild.md", "C_GroupGetNextSibling.md", "C_GroupGetParent.md", "C_GroupMoveAfter.md", "C_GroupMoveBefore.md", "C_GroupSetParent.md"]
---
# C_GroupGetPrevSibling

## Signature
```c
void C_GroupGetPrevSibling(
    TOrcFxAPIHandle ObjectHandle,
    TOrcFxAPIHandle *lpSiblingObjectHandle,
    int *lpStatus
);
```

## Description

`C_GroupGetPrevSibling` retrieves the previous sibling of an object in the model's group structure.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object. This must be an object from the user-defined part of the group structure. That is an object that is not part of the _Shared Data_ branch. |
| lpSiblingObjectHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which the sibling object handle will be returned. If there is no previous sibling object because this is the first object at this level, a value of `NULL` is returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The sibling object handle is returned via `lpSiblingObjectHandle`, and status via `lpStatus`. |

## Notes
- The `ObjectHandle` must be from the user-defined part of the group structure (not the _Shared Data_ branch).

## See Also
- [[C_GroupGetFirstChild.md]] -- get the first child of an object
- [[C_GroupGetNextSibling.md]] -- get the next sibling of an object
- [[C_GroupGetParent.md]] -- get the parent of an object
- [[C_GroupMoveAfter.md]] -- move an object after another
- [[C_GroupMoveBefore.md]] -- move an object before another
- [[C_GroupSetParent.md]] -- set the parent of an object
