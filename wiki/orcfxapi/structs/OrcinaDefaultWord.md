---
title: "OrcinaDefaultWord"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/OrcinaDefaultWord.htm"
source_hash: "595a01f94819f086550031a7e92b50029d21b24d.html"
topics: [constants, sentinel-value, default, integer]
---
# OrcinaDefaultWord

## Purpose
The integer representation of data values which are displayed as **~** (tilde) in OrcaFlex. This sentinel value means "use the default value" when passed to API functions for integer data items.

## Definition
```c
#define OrcinaDefaultWord 65500
```

## Usage
This value is used with `C_SetDataInteger` to reset an integer data item to its default value, and may be returned by `C_GetDataInteger` when an integer data item has its default value.

## See Also
- [[C_GetDataInteger]]
- [[C_SetDataInteger]]
