---
title: "C_SolveEquation"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SolveEquation(INT_PTR Data, TSolveEquationCalcYProc SolveEquationCalcYProc, double *lpX, double TargetY, const TSolveEquationParameters *lpSolveEquationParameters, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SolveEquation.htm"
source_hash: "fbff0e59d455914d4e233ba7f009b0b2df52af1f.html"
topics: [solve, equation, newton-raphson, root-finding, callback]
related_functions: ["C_GetDefaultSolveEquationParameters.md", "TSolveEquationParameters.md", "SolveEquationCalcYProc.md"]
---
# C_SolveEquation

## Signature
```c
void C_SolveEquation(
    INT_PTR Data,
    TSolveEquationCalcYProc SolveEquationCalcYProc,
    double *lpX,
    double TargetY,
    const TSolveEquationParameters *lpSolveEquationParameters,
    int *lpStatus
);
```

## Description
`C_SolveEquation` is used to solve equations of the form $Y(X) = TargetY$ where $Y(X)$ is an application-defined function. That is a value of $X$ is found which satisfies the above equation. `C_SolveEquation` currently uses the Newton-Raphson method to solve the equation. Newton-Raphson is an iterative solution method that repeatedly calls $Y(X)$. After each call to $Y(X)$ it chooses a better estimate of $X$ and then calls $Y(X)$ again. This is repeated until either:

- An $X$ is chosen which satisfies $|Y(X) - TargetY| < Tolerance$ (Tolerance is specified in `lpSolveEquationParameters`), or
- More than `MaxNumberOfIterations` iterations have been used (`MaxNumberOfIterations` is specified in `lpSolveEquationParameters`).

Note that the equation is only solved up to a tolerance because machine accuracy makes it impossible in general to find an exact solution.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| Data | INT_PTR | IN | An application defined value that is passed to the callback function `SolveEquationCalcYProc`. |
| SolveEquationCalcYProc | TSolveEquationCalcYProc | IN | A callback function which defines $Y(X)$. |
| lpX | double* | IN/OUT | On calling the function this parameter specifies the initial value of $X$ used by the solution algorithm. In general, the closer this value is to the solution, the faster the solution will be found. On successful return from the function this parameter contains the solution to the equation. |
| TargetY | double | IN | The value used in the equation $Y(X) = TargetY$. |
| lpSolveEquationParameters | const TSolveEquationParameters* | IN | Points to a structure containing the convergence parameters for the solve equation algorithm. Before calling, set the `Size` member to `sizeof(TSolveEquationParameters)`. If `NULL`, default convergence parameters are used (same as returned by `C_GetDefaultSolveEquationParameters`). |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[TSolveEquationParameters.md]] -- convergence parameters struct
- [[C_GetDefaultSolveEquationParameters.md]] -- get default solver parameters
- [[SolveEquationCalcYProc.md]] -- callback function prototype
