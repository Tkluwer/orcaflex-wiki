---
title: "C_SetLineUserSpecifiedStartingShape"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SetLineUserSpecifiedStartingShape(TOrcFxAPIHandle ObjectHandle, TVector *lpStartingShape, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SetLineUserSpecifiedStartingShape.htm"
source_hash: "57068f07f137a3ef2c9e2e99cf46d195444e5cdc.html"
topics: [set, line, starting-shape, statics, performance]
related_functions: ["C_SetDataDouble.md", "C_UseCalculatedPositionsForStatics.md"]
---
# C_SetLineUserSpecifiedStartingShape

## Signature
```c
void C_SetLineUserSpecifiedStartingShape(
    TOrcFxAPIHandle ObjectHandle,
    TVector *lpStartingShape,
    int *lpStatus
);
```

## Description
Call `C_SetLineUserSpecifiedStartingShape` to set an OrcaFlex line's user specified starting shape data. This call is identical to making a series of calls to `C_SetDataDouble` to set each data item in the table individually. However, using this function is much faster than calling `C_SetDataDouble`. You should also consider using `C_UseCalculatedPositionsForStatics` for this purpose if appropriate.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the line. |
| lpStartingShape | TVector* | IN | Points to an array of vectors holding the starting shape. This array must contain $N-2$ vectors where $N$ is the total number of nodes in the line. The starting shape positions for the first and last nodes of the line are not editable and so the first element of the array contains the starting shape position for node 2, the next element is the starting shape position for node 3 and so on. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[C_SetDataDouble.md]] -- set individual double data values (slower alternative)
- [[C_UseCalculatedPositionsForStatics.md]] -- alternative: use calculated positions for statics
