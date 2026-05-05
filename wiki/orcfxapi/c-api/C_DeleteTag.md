---
title: "C_DeleteTag"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_DeleteTag(TOrcFxAPIHandle ObjectHandle, LPCTSTR lpName, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_DeleteTag.htm"
source_hash: "ebdf90f317487ed38cf5244937b990b931551be4.html"
topics: ["data", "tags", "delete"]
related_functions: ["C_ClearTags.md", "C_DestroyTags.md", "C_GetTag.md", "C_GetTagCount.md", "C_GetTags.md", "C_SetTag.md"]
---
# C_DeleteTag

## Signature
```c
void C_DeleteTag(
    TOrcFxAPIHandle ObjectHandle,
    LPCTSTR lpName,
    int *lpStatus
);
```

## Description
Call `C_DeleteTag` to delete a tag from the specified object.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object. |
| lpName | LPCTSTR | IN | Points to a null-terminated string containing the name of the tag. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## Notes
The Unicode function name is `C_DeleteTagW` and the ANSI function name is `C_DeleteTagA`.

## See Also
- [[C_ClearTags.md]] -- deletes all tags
- [[C_DestroyTags.md]] -- destroys tag resources
- [[C_GetTag.md]] -- gets a tag value
- [[C_GetTagCount.md]] -- gets the number of tags
- [[C_GetTags.md]] -- gets all tags
- [[C_SetTag.md]] -- sets a tag value
