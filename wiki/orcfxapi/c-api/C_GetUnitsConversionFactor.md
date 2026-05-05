---
title: "C_GetUnitsConversionFactor"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetUnitsConversionFactor(TOrcFxAPIHandle ObjectHandle, LPCTSTR lpUnits, double *lpConversionFactor, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetUnitsConversionFactor.htm"
source_hash: "96ce8c27e5576ea0b9e3641cdcfc1706f4300bf4.html"
topics: [c-api, general, units]
related_functions: []
---
# C_GetUnitsConversionFactor

## Signature
```c
void C_GetUnitsConversionFactor(
    TOrcFxAPIHandle ObjectHandle,
    LPCTSTR lpUnits,
    double *lpConversionFactor,
    int *lpStatus
);
```

## Description
`C_GetUnitsConversionFactor` calculates the scaling factor required to convert between a value in the model unit system and the SI unit system.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of an object. The conversion factor is calculated using the units of the model that owns this object. |
| lpUnits | LPCTSTR | IN | A string which defines the units of the value to be converted. The string is made up of zero or more fundamental components, separated by `"."` or `"/"`. The fundamental components are of the form `"<base_unit>^N"`, where `<base_unit>` denotes the physical quantity, e.g. length, mass, etc., and N is the exponent. If the exponent is omitted, then its value is taken to be 1. The possible values for the base unit are: `"LL"` (length), `"MM"` (mass), `"TT"` (time), `"FF"` (force), `"$S"` (stress or pressure), `"$E"` (energy), `"$P"` (power). Examples: `"LL^2"` (area), `"FF.LL"` (moment), `"LL.TT^-1"` (velocity), `"MM/LL^3"` (density), `"FF/LL^2"` (stress or pressure, equivalent to `"$S"`). |
| lpConversionFactor | double* | OUT | Points to a variable in which the conversion factor is returned. Multiply by this conversion factor to convert a value from SI units into model units. Divide by this conversion factor to convert a value from model units into SI units. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The conversion factor is returned via `lpConversionFactor`, and status via `lpStatus`. |

## Unicode and ANSI
The Unicode function name is `C_GetUnitsConversionFactorW` and the ANSI function name is `C_GetUnitsConversionFactorA`.

## See Also
- (No closely related get/set function pair.)
