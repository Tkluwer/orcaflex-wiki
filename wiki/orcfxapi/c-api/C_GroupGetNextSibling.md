---
title: "C_GroupGetNextSibling"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GroupGetNextSibling(TOrcFxAPIHandle ObjectHandle, TOrcFxAPIHandle *lpSiblingObjectHandle, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GroupGetNextSibling.htm"
source_hash: "95f9a27c7883e4d7003ecfc37188198459cd7b86.html"
topics: [c-api, general, group-structure]
related_functions: ["C_GroupGetFirstChild.md", "C_GroupGetParent.md", "C_GroupGetPrevSibling.md", "C_GroupMoveAfter.md", "C_GroupMoveBefore.md", "C_GroupSetParent.md"]
---
# C_GroupGetNextSibling

## Signature
```c
void C_GroupGetNextSibling(
    TOrcFxAPIHandle ObjectHandle,
    TOrcFxAPIHandle *lpSiblingObjectHandle,
    int *lpStatus
);
```

## Description

`C_GroupGetNextSibling` retrieves the next sibling of an object in the model's group structure.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object. This must be an object from the user-defined part of the group structure. That is an object that is not part of the _Shared Data_ branch. |
| lpSiblingObjectHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which the sibling object handle will be returned. If there is no next sibling object because this is the last object at this level, a value of `NULL` is returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The sibling object handle is returned via `lpSiblingObjectHandle`, and status via `lpStatus`. |

## Notes
- The `ObjectHandle` must be from the user-defined part of the group structure (not the _Shared Data_ branch).

## See Also
- [[C_GroupGetFirstChild.md]] -- get the first child of an object
- [[C_GroupGetParent.md]] -- get the parent of an object
- [[C_GroupGetPrevSibling.md]] -- get the previous sibling of an object
- [[C_GroupMoveAfter.md]] -- move an object after another
- [[C_GroupMoveBefore.md]] -- move an object before another
- [[C_GroupSetParent.md]] -- set the parent of an object
