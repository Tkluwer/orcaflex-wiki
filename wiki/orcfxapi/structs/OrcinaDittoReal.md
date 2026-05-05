---
title: "OrcinaDittoReal"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/OrcinaDittoReal.htm"
source_hash: "033fb05ff5698f99046886d0d58c5ccd7d1d3dd8.html"
topics: [constants, sentinel-value, ditto]
---
# OrcinaDittoReal

## Purpose
Returns the floating point representation of data values which are displayed as **"** (double quote / ditto) in OrcaFlex. This sentinel value means "same as the value above" in table data.

## Declaration
```c
double OrcinaDittoReal(void);
```

## Usage
This value is used with `C_SetDataDouble` to indicate that a value in a tabular data item should use the ditto convention (same as the value in the previous row).

## See Also
- [[C_GetDataDouble]]
- [[C_SetDataDouble]]
