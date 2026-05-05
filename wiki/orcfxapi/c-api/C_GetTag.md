---
title: "C_GetTag"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "int C_GetTag(TOrcFxAPIHandle ObjectHandle, LPTCSTR lpName, LPTSTR lpValue, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetTag.htm"
source_hash: "4c2bd6ad3cf7288f4f24e4e2a4d17263e6d320e3.html"
topics: [c-api, data, tags]
related_functions: ["C_SetTag.md", "C_GetTagCount.md", "C_GetTags.md", "C_DeleteTag.md", "C_ClearTags.md"]
---
# C_GetTag

## Signature
```c
int C_GetTag(
    TOrcFxAPIHandle ObjectHandle,
    LPTCSTR lpName,
    LPTSTR lpValue,
    int *lpStatus
);
```

## Description
Call `C_GetTag` to get the value of an object tag.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object. |
| lpName | LPTCSTR | IN | Points to a null-terminated string containing the name of the tag. |
| lpValue | LPTSTR | OUT | Points to a block of memory to receive the tag value string. The block of memory must be large enough for the string. To find out how much memory to allocate call `C_GetTag` passing `NULL` as the `lpValue` parameter and use the return value to determine how much memory to allocate. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| int | The length of the tag value string (including the null-terminating character). |

## Remarks
If the object does not contain a tag with the specified name, a status of `stTagNotFound` will be returned. This can be used to test whether or not an object contains a specific tag. Call `C_GetTag` passing `NULL` as the `lpValue` parameter, and check the returned status against `stTagNotFound`.

## Unicode and ANSI
The Unicode function name is `C_GetTagW` and the ANSI function name is `C_GetTagA`.

## See Also
- [[C_ClearTags.md]] -- clears tags for an object
- [[C_DeleteTag.md]] -- deletes a specific tag
- [[C_DestroyTags.md]] -- destroys a TObjectTags structure
- [[C_GetTagCount.md]] -- gets the number of tags defined for an object
- [[C_GetTags.md]] -- gets all tags for an object
- [[C_SetTag.md]] -- sets a tag value
