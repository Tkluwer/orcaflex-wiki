---
title: "C_ClearTags"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_ClearTags(TOrcFxAPIHandle ObjectHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_ClearTags.htm"
source_hash: "2ca721bd2619a960bd058f95e1021101732758bc.html"
topics: ["data", "tags"]
related_functions: ["C_DeleteTag.md", "C_DestroyTags.md", "C_GetTag.md", "C_GetTagCount.md", "C_GetTags.md", "C_SetTag.md"]
---
# C_ClearTags

## Signature
```c
void C_ClearTags(
    TOrcFxAPIHandle ObjectHandle,
    int *lpStatus
);
```

## Description
Call `C_ClearTags` to delete all tags from the specified object.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_DeleteTag.md]] -- deletes a single tag
- [[C_DestroyTags.md]] -- destroys tag resources
- [[C_GetTag.md]] -- gets a tag value
- [[C_GetTagCount.md]] -- gets the number of tags
- [[C_GetTags.md]] -- gets all tags
- [[C_SetTag.md]] -- sets a tag value
