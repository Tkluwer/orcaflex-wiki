---
title: "OrcinaUndefinedReal"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/OrcinaUndefinedReal.htm"
source_hash: "8f835d197b7769e00783110d8abd4567e01bddac.html"
topics: [constants, sentinel-value, undefined]
---
# OrcinaUndefinedReal

## Purpose
Returns the floating point representation of data values which are displayed as **?** (question mark) in OrcaFlex. This sentinel value represents an undefined or unset value.

## Declaration
```c
double OrcinaUndefinedReal(void);
```

## Usage
This value is returned when a data item or result has no defined value. For example, `TSimulationTimeStatus.CurrentTime` returns `OrcinaUndefinedReal()` if a simulation has not started.

## See Also
- [[C_GetDataDouble]]
- [[C_SetDataDouble]]
