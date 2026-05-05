---
title: "C_AnalyseExtrema"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_AnalyseExtrema(double *lpValues, int Count, double *lpMaximum, double *lpMinimum, int *lpIndexOfMaximum, int *lpIndexOfMinimum, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_AnalyseExtrema.htm"
source_hash: "c920ff998972de4166a05eb6e8b9a50f0c7157bf.html"
topics: ["results", "extrema", "statistics"]
related_functions: []
---
# C_AnalyseExtrema

## Signature
```c
void C_AnalyseExtrema(
    double *lpValues,
    int Count,
    double *lpMaximum,
    double *lpMinimum,
    int *lpIndexOfMaximum,
    int *lpIndexOfMinimum,
    int *lpStatus
);
```

## Description
`C_AnalyseExtrema` locates the minimum and maximum values in an array of floating point values. Values of `OrcinaNullReal()` are ignored; values of `OrcinaDefaultReal()` and `OrcinaUndefinedReal()` result in an error.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| lpValues | double* | IN | Points to the beginning of the array of values. |
| Count | int | IN | The number of values in the array. Count must be greater than zero. |
| lpMaximum | double* | OUT | Points to a variable in which the maximum value in the array will be returned. |
| lpMinimum | double* | OUT | Points to a variable in which the minimum value in the array will be returned. |
| lpIndexOfMaximum | int* | OUT | Points to a variable in which the index of maximum value in the array will be returned. This index is zero-based so a value of zero refers to the first value in the array. |
| lpIndexOfMinimum | int* | OUT | Points to a variable in which the index of minimum value in the array will be returned. This index is zero-based so a value of zero refers to the first value in the array. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[OrcinaNullReal.md]] -- sentinel value ignored during analysis
- [[OrcinaDefaultReal.md]] -- sentinel value that causes an error
- [[OrcinaUndefinedReal.md]] -- sentinel value that causes an error
