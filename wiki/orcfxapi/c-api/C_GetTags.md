---
title: "C_GetTags"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetTags(TOrcFxAPIHandle ObjectHandle, TObjectTags *lpTags, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetTags.htm"
source_hash: "07d307687652dd2e50db4d6523e81b58a2954a09.html"
topics: [c-api, data, tags]
related_functions: ["C_GetTag.md", "C_GetTagCount.md", "C_SetTag.md", "C_DestroyTags.md", "C_ClearTags.md"]
---
# C_GetTags

## Signature
```c
void C_GetTags(
    TOrcFxAPIHandle ObjectHandle,
    TObjectTags *lpTags,
    int *lpStatus
);
```

## Description
Call `C_GetTags` to get all the tags defined for an object.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object. |
| lpTags | TObjectTags* | IN | Points to a `TObjectTags` structure. If the function call is successful, this structure will be populated with the object's tags. The memory allocated by this function must be deallocated by calling [[C_DestroyTags.md]]. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Tags are returned via `lpTags`, and status via `lpStatus`. |

## Remarks
The memory allocated by this function must be deallocated by calling [[C_DestroyTags.md]].

## Unicode and ANSI
The Unicode function name is `C_GetTagsW` and the ANSI function name is `C_GetTagsA`.

## See Also
- [[C_ClearTags.md]] -- clears tags for an object
- [[C_DeleteTag.md]] -- deletes a specific tag
- [[C_DestroyTags.md]] -- destroys a TObjectTags structure
- [[C_GetTag.md]] -- gets a tag value by name
- [[C_GetTagCount.md]] -- gets the number of tags defined for an object
- [[C_SetTag.md]] -- sets a tag value
