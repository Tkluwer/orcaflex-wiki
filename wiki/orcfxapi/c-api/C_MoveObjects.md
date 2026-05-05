---
title: "C_MoveObjects"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_MoveObjects(const TMoveObjectSpecification *lpSpecification, int PointCount, const TMoveObjectPoint *lpPoints, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_MoveObjects.htm"
source_hash: "f4aee4b042582711fff4833858a04e0411f33fe1.html"
topics: [move, objects, wizard, model]
related_functions: ["TMoveObjectPoint.md", "TMoveObjectSpecification.md"]
---
# C_MoveObjects

## Signature
```c
void C_MoveObjects(
    const TMoveObjectSpecification *lpSpecification,
    int PointCount,
    const TMoveObjectPoint *lpPoints,
    int *lpStatus
);
```

## Description
`C_MoveObjects` exposes the functionality of the OrcaFlex move selected objects wizard.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| lpSpecification | const TMoveObjectSpecification* | IN | Points to a `TMoveObjectSpecification` structure specifying how to move the points. |
| PointCount | int | IN | The number of points to move. |
| lpPoints | const TMoveObjectPoint* | IN | Points to an array of points to be moved. The array must contain `PointCount` points. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function does not return a value. Status is returned via lpStatus. |

## See Also
- [[TMoveObjectPoint.md]] — structure representing a point to move
- [[TMoveObjectSpecification.md]] — structure specifying how to move objects
