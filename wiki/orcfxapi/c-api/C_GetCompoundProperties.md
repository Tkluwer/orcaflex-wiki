---
title: "C_GetCompoundProperties"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetCompoundProperties(int ObjectCount, TOrcFxAPIHandle *lpObjects, TOrcFxAPIHandle ReferenceObject, LPCTSTR lpReferencePoint, TCompoundProperties *lpProperties, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetCompoundProperties.htm"
source_hash: "4b6f4810d65a0027f3119dc28c06dbf67c501882.html"
topics: [c-api, compound-properties, object-collection]
related_functions: []
---
# C_GetCompoundProperties

## Signature
```c
void C_GetCompoundProperties(
    int ObjectCount,
    TOrcFxAPIHandle *lpObjects,
    TOrcFxAPIHandle ReferenceObject,
    LPCTSTR lpReferencePoint,
    TCompoundProperties *lpProperties,
    int *lpStatus
);
```

## Description
`C_GetCompoundProperties` reports overall properties for a collection of objects.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectCount | int | IN | The length of the `lpObjects` array. |
| lpObjects | TOrcFxAPIHandle* | IN | Pointer to an array of object handles that specifies the collection of objects whose properties are to be returned. |
| ReferenceObject | TOrcFxAPIHandle | IN | Properties are reported with respect to this object's axes. If no reference object is specified (i.e. `NULL` is passed), then the default reference object and point are used. The default reference object is an object at the root of one of the connection trees. The connection trees are determined by the connections between the specified objects. If object A is connected to object B, then object B is the parent object. A root object is one with no parent. If there are multiple root objects in the array of specified objects, then the choice of default object is made arbitrarily. Consequently, you should only use the default reference object when there is a single root object. |
| lpReferencePoint | LPCTSTR | IN | Some objects have multiple axis systems, for instance line end A and end B. Pass the name of the point to specify which of the axis systems is used. For lines, the reference points for the ends are named `"end A"`, `"end B"`. If the line has mid-line connections, then these have names like `"connection at node 2"`. For links, the reference points for the ends are named `"end A"`, `"end B"`. For winches, the reference points for the connections are named `"connection 1"`, `"connection 2"`, etc. All other objects have a single axis system and you should pass `NULL`. The reference point is only used if a reference object is specified. If no reference object is specified, the default reference point is used. This is `"end A"` for lines and links, and `"connection 1"` for winches. |
| lpProperties | TCompoundProperties* | IN | Points to a structure in which the properties will be returned. Before calling `C_GetCompoundProperties`, set the `Size` member of the `TCompoundProperties` structure to `sizeof(TCompoundProperties)`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Results are returned via `lpProperties` and status via `lpStatus`. |

## Notes
The Unicode function name is `C_GetCompoundPropertiesW` and the ANSI function name is `C_GetCompoundPropertiesA`.

## See Also
- [[TCompoundProperties.md]] -- structure receiving compound properties
