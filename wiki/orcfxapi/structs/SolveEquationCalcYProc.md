---
title: "SolveEquationCalcYProc"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/SolveEquationCalcYProc.htm"
source_hash: "e149ec6f1501260f6babdaa879a947b07f690889.html"
topics: [callback, solver, equation]
---
# SolveEquationCalcYProc

## Signature
```c
double __stdcall SolveEquationCalcYProc(
    INT_PTR Data,
    double X,
    int *lpCallBackStatus
);
```

## Purpose
Application-defined callback function used by `C_SolveEquation`. This function implements the function Y(X). `C_SolveEquation` solves equations of the form Y(X) = TargetY where Y(X) is this callback function and TargetY is a parameter of `C_SolveEquation`. This function is called repeatedly as `C_SolveEquation` searches for a solution.

## Parameters
| Name | Direction | Description |
|------|-----------|-------------|
| Data | IN | The application-defined value that was passed to `C_SolveEquation`. |
| X | IN | The latest estimate of X. |
| lpCallBackStatus | IN/OUT | Points to an `int` variable. On entry it has value `stOK`. Leave unaltered if Y(X) is calculated successfully. Set to `stOperationCancelled` to cancel. Set to a value other than `stOK` (you can define your own constants with values above `stUserDefinedError`) to indicate calculation failure. |

## Returns
| Type | Description |
|------|-------------|
| double | The value Y(X). If `lpCallbackStatus` is set to a value other than `stOK`, this return value is ignored. |

## Notes
- This callback is called repeatedly by the solver as it converges on a solution.
- The callback must be deterministic -- given the same X, it must return the same Y.
- The callback should not have side effects that interfere with the model state.
- Status codes: `stOK`, `stOperationCancelled`, `stUserDefinedError` are defined in `OrcFxAPI.h`.

## See Also
- [[C_SolveEquation]]
