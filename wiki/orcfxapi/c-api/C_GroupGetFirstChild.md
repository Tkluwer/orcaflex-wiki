---
title: "C_GroupGetFirstChild"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GroupGetFirstChild(TOrcFxAPIHandle ObjectHandle, TOrcFxAPIHandle *lpChildObjectHandle, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GroupGetFirstChild.htm"
source_hash: "def1d0377173ba375e5396c1b5f92bbf15873426.html"
topics: [c-api, general, group-structure]
related_functions: ["C_GroupGetNextSibling.md", "C_GroupGetParent.md", "C_GroupGetPrevSibling.md", "C_GroupMoveAfter.md", "C_GroupMoveBefore.md", "C_GroupSetParent.md"]
---
# C_GroupGetFirstChild

## Signature
```c
void C_GroupGetFirstChild(
    TOrcFxAPIHandle ObjectHandle,
    TOrcFxAPIHandle *lpChildObjectHandle,
    int *lpStatus
);
```

## Description

`C_GroupGetFirstChild` retrieves the first child of an object in the model's group structure.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object. This can be either a model handle, or an object handle. If an object handle is passed, it must be an object from the user-defined part of the group structure. That is an object that is not part of the _Shared Data_ branch. |
| lpChildObjectHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which the child object handle will be returned. If there are no children, a value of `NULL` is returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The child object handle is returned via `lpChildObjectHandle`, and status via `lpStatus`. |

## Notes
- The `ObjectHandle` can be a model handle (to traverse from the root of the workspace) or an object handle from the user-defined part of the group structure.
- Objects in the _Shared Data_ branch cannot be used as the `ObjectHandle`.

## See Also
- [[C_GroupGetNextSibling.md]] -- get the next sibling of an object
- [[C_GroupGetParent.md]] -- get the parent of an object
- [[C_GroupGetPrevSibling.md]] -- get the previous sibling of an object
- [[C_GroupMoveAfter.md]] -- move an object after another
- [[C_GroupMoveBefore.md]] -- move an object before another
- [[C_GroupSetParent.md]] -- set the parent of an object
