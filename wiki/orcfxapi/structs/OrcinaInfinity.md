---
title: "OrcinaInfinity"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/OrcinaInfinity.htm"
source_hash: "8ec7069fd67d1e35a387205afabd46e865747bc7.html"
topics: [constants, sentinel-value, infinity]
---
# OrcinaInfinity

## Purpose
Returns the floating point representation of data values which are displayed as **Infinity** in OrcaFlex. This sentinel value represents an unbounded or infinite quantity.

## Declaration
```c
double OrcinaInfinity(void);
```

## Usage
This value is used to represent infinity for data items that support it, such as unbounded upper limits. It can be passed to `C_SetDataDouble` and may be returned by `C_GetDataDouble`.

## See Also
- [[C_GetDataDouble]]
- [[C_SetDataDouble]]
