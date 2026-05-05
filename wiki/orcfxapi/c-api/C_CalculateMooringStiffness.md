---
title: "C_CalculateMooringStiffness"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_CalculateMooringStiffness(int VesselCount, const TOrcFxAPIHandle *lpVessels, double *lpStiffness, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_CalculateMooringStiffness.htm"
source_hash: "fe410640395295670ebb3377b1cbd1e43288dad6.html"
topics: ["calculation", "mooring", "stiffness", "vessel"]
related_functions: []
---
# C_CalculateMooringStiffness

## Signature
```c
void C_CalculateMooringStiffness(
    int VesselCount,
    const TOrcFxAPIHandle *lpVessels,
    double *lpStiffness,
    int *lpStatus
);
```

## Description
`C_CalculateMooringStiffness` calculates the mooring stiffness matrix for one or more vessel objects.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| VesselCount | int | IN | The number of vessels to be considered in the analysis. |
| lpVessels | const TOrcFxAPIHandle* | IN | Points to an array of `TOrcFxAPIHandle` of length `VesselCount` containing the vessels to be considered. |
| lpStiffness | double* | OUT | Points to an array of `double` of length $6N \times 6N$ where $N$ is the number of vessels to be considered, that is `VesselCount`. The function populates the array with the stiffness matrix, stored in row-major order. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## Notes
The vessel objects must all be part of the same model. The model must be in the statics completed state.

## See Also
- [[C_CalculateStatics.md]] -- performs the statics calculation required before calling this function
