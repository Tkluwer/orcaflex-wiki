---
title: "C_GetDefaultSolveEquationParameters"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetDefaultSolveEquationParameters(TSolveEquationParameters *lpSolveEquationParameters, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetDefaultSolveEquationParameters.htm"
source_hash: "50c179b2805a9d6a38a01e74aa68ac57865f0e4e.html"
topics: [c-api, calculation, solve-equation, default-parameters]
related_functions: ["C_SolveEquation.md"]
---
# C_GetDefaultSolveEquationParameters

## Signature
```c
void C_GetDefaultSolveEquationParameters(
    TSolveEquationParameters *lpSolveEquationParameters,
    int *lpStatus
);
```

## Description
`C_GetDefaultSolveEquationParameters` gets the default convergence parameters for `C_SolveEquation`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| lpSolveEquationParameters | TSolveEquationParameters* | OUT | Points to a structure in which the default convergence parameters will be returned. Before calling `C_GetDefaultSolveEquationParameters`, set the `Size` member of the `TSolveEquationParameters` structure to `sizeof(TSolveEquationParameters)`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Results are returned via `lpSolveEquationParameters`, and status via `lpStatus`. |

## See Also
- [[C_SolveEquation.md]] -- solves a nonlinear equation using these parameters
- [[TSolveEquationParameters.md]] -- structure containing convergence parameters
