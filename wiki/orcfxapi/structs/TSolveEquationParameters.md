---
title: "TSolveEquationParameters"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TSolveEquationParameters.htm"
source_hash: "367e855684e0b72f6cdd1ac060fd3de8589f9dac.html"
topics: [struct, solver, equation, convergence]
related_functions: ["C_SolveEquation", "C_GetDefaultSolveEquationParameters"]
---
# TSolveEquationParameters

## Purpose
The `TSolveEquationParameters` data structure holds the convergence parameters used by `C_SolveEquation`.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set to `sizeof(TSolveEquationParameters)` before calling a function with a `TSolveEquationParameters` parameter. |
| MaxNumberOfIterations | int | The maximum number of steps that `C_SolveEquation` will use when trying to solve the given equation. |
| Tolerance | double | Controls the accuracy of the solution. `C_SolveEquation` searches for a value of X which satisfies: \|Y(X) - TargetY\| < Tolerance. |
| MaxStep | double | Limits the change in X value from one iteration to the next. `C_SolveEquation` will not choose a value more than `MaxStep` away from the previous value of X. |
| Delta | double | A perturbation size, used to calculate the derivative of Y. Should always be less than the tolerance specified. If the latest estimate of the solution is X, then the derivative will be estimated as (Y(X+deltaX) - Y(X)) / deltaX, where deltaX = Delta * X. |

## Used By
- [[C_SolveEquation]]
- [[C_GetDefaultSolveEquationParameters]]
