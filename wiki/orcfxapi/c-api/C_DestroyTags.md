---
title: "C_DestroyTags"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_DestroyTags(const TObjectTags *lpTags, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_DestroyTags.htm"
source_hash: "7c05d11410d09310ccb915c927fe79b4b6d1237d.html"
topics: ["data", "tags", "destroy"]
related_functions: ["C_ClearTags.md", "C_DeleteTag.md", "C_GetTag.md", "C_GetTagCount.md", "C_GetTags.md", "C_SetTag.md"]
---
# C_DestroyTags

## Signature
```c
void C_DestroyTags(
    const TObjectTags *lpTags,
    int *lpStatus
);
```

## Description
Call `C_DestroyTags` to deallocate memory allocated by a call to `C_GetTags`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| lpTags | const TObjectTags* | IN | Points to a `TObjectTags` structure that was previously populated by a successful call to `C_GetTags`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## Notes
The Unicode function name is `C_DestroyTagsW` and the ANSI function name is `C_DestroyTagsA`.

## See Also
- [[C_ClearTags.md]] -- deletes all tags
- [[C_DeleteTag.md]] -- deletes a single tag
- [[C_GetTag.md]] -- gets a tag value
- [[C_GetTagCount.md]] -- gets the number of tags
- [[C_GetTags.md]] -- gets all tags
- [[C_SetTag.md]] -- sets a tag value
