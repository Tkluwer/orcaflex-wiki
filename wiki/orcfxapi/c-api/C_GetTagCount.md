---
title: "C_GetTagCount"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "int C_GetTagCount(TOrcFxAPIHandle ObjectHandle, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetTagCount.htm"
source_hash: "60503b93e9ce99ed0c671c65c05d6d3f4a00b96a.html"
topics: [c-api, data, tags]
related_functions: ["C_GetTag.md", "C_GetTags.md", "C_SetTag.md", "C_ClearTags.md", "C_DeleteTag.md"]
---
# C_GetTagCount

## Signature
```c
int C_GetTagCount(
    TOrcFxAPIHandle ObjectHandle,
    int *lpStatus
);
```

## Description
Call `C_GetTagCount` to get the number of tags defined for an object.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| int | The number of tags defined for the specified object. |

## Notes
The Unicode function name is `C_GetTagCountW` and the ANSI function name is `C_GetTagCountA`.

## See Also
- [[C_ClearTags.md]] -- clears tags for an object
- [[C_DeleteTag.md]] -- deletes a specific tag
- [[C_DestroyTags.md]] -- destroys a TObjectTags structure
- [[C_GetTag.md]] -- gets a tag value by name
- [[C_GetTags.md]] -- gets all tags for an object
- [[C_SetTag.md]] -- sets a tag value
