---
title: "OrcinaNullReal"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/OrcinaNullReal.htm"
source_hash: "e390e789d247d1972e18f73f89680c6dd1df8ba6.html"
topics: [constants, sentinel-value, null, not-applicable]
---
# OrcinaNullReal

## Purpose
Returns the floating point representation of data values which are displayed as **N/A** (not applicable) in OrcaFlex. This sentinel value represents a result that is not applicable or not available.

This value can be returned by `C_GetTimeHistory2` for a line touchdown point if no nodes are in contact with the seabed.

## Declaration
```c
double OrcinaNullReal(void);
```

## Usage
This value is returned by result functions when a result is not applicable. It should be checked against results to determine if a value is valid.

## See Also
- [[TObjectExtra2]]
- [[C_GetTimeHistory2]]
