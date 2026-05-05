---
title: "C_GetLineTypeHandles"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetLineTypeHandles(TOrcFxAPIHandle ObjectHandle, int NodeNum, TOrcFxAPIHandle *lpInLineTypeHandle, TOrcFxAPIHandle *lpOutLineTypeHandle, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetLineTypeHandles.htm"
source_hash: "f5623b7d6cab168d9b572c6aa59fcfbd656bbd35.html"
topics: [c-api, line, line-type, handle]
related_functions: []
---
# C_GetLineTypeHandles

## Signature
```c
void C_GetLineTypeHandles(
    TOrcFxAPIHandle ObjectHandle,
    int NodeNum,
    TOrcFxAPIHandle *lpInLineTypeHandle,
    TOrcFxAPIHandle *lpOutLineTypeHandle,
    int *lpStatus
);
```

## Description
Call `C_GetLineTypeHandles` to find the object handles for the line types used to define the properties of the segments either side of a node.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of an OrcaFlex line object. |
| NodeNum | int | IN | The number of the node object you are referring to. The first node is numbered 1, the next node 2 and so on. These are the same node numberings as used by OrcaFlex. |
| lpInLineTypeHandle | TOrcFxAPIHandle* | OUT | Points to a variable which will receive the handle of the OrcaFlex line type object used to define the properties of the segment before the specified node. For the first node no such object exists and `NULL` will be returned. |
| lpOutLineTypeHandle | TOrcFxAPIHandle* | OUT | Points to a variable which will receive the handle of the OrcaFlex line type object used to define the properties of the segment following the specified node. For the last node no such object exists and `NULL` will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Line type handles are returned via `lpInLineTypeHandle` and `lpOutLineTypeHandle`, and status via `lpStatus`. |

## See Also
- (No closely related setter or complementary function.)
