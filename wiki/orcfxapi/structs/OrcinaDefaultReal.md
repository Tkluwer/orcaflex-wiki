---
title: "OrcinaDefaultReal"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/OrcinaDefaultReal.htm"
source_hash: "915fecd4edae65b210d9d5a7d3b058e666763d2c.html"
topics: [constants, sentinel-value, default]
---
# OrcinaDefaultReal

## Purpose
Returns the floating point representation of data values which are displayed as **~** (tilde) in OrcaFlex. This sentinel value means "use the default value" when passed to API functions.

## Declaration
```c
double OrcinaDefaultReal(void);
```

## Usage
This value is used with `C_SetDataDouble` to reset a data item to its default value, and may be returned by `C_GetDataDouble` when a data item has its default value.

## See Also
- [[C_GetDataDouble]]
- [[C_SetDataDouble]]
