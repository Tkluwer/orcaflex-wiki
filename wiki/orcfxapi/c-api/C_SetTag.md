---
title: "C_SetTag"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SetTag(TOrcFxAPIHandle ObjectHandle, LPCTSTR lpName, LPCTSTR lpValue, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SetTag.htm"
source_hash: "c2d4738a6acd8c4fa2cf2e91e6f0f263aa046708.html"
topics: [set, tag, metadata, object]
related_functions: ["C_GetTag.md", "C_GetTagCount.md", "C_GetTags.md", "C_ClearTags.md", "C_DeleteTag.md", "C_DestroyTags.md"]
---
# C_SetTag

## Signature
```c
void C_SetTag(
    TOrcFxAPIHandle ObjectHandle,
    LPCTSTR lpName,
    LPCTSTR lpValue,
    int *lpStatus
);
```

## Description
Call `C_SetTag` to add or modify a tag for the specified object.

**Unicode/ANSI**: The Unicode function name is `C_SetTagW` and the ANSI function name is `C_SetTagA`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object. |
| lpName | LPCTSTR | IN | Points to a null-terminated string containing the name of the tag. |
| lpValue | LPCTSTR | IN | The value of the tag. If the object already has a tag with the specified name, its value will be modified, otherwise a new tag will be added. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[C_ClearTags.md]] -- clear all tags
- [[C_DeleteTag.md]] -- delete a specific tag
- [[C_DestroyTags.md]] -- destroy the tags collection
- [[C_GetTag.md]] -- get a tag value by name
- [[C_GetTagCount.md]] -- get the number of tags
- [[C_GetTags.md]] -- get all tags
