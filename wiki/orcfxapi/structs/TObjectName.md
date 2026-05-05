---
title: "TObjectName"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TObjectName.htm"
source_hash: "51e54305c73db9737efb217262263ed17dd9d2b7.html"
topics: [struct, object-name, string-type]
related_functions: ["TObjectInfo"]
---
# TObjectName

## Purpose
`TObjectName` is a string type representing the name of an object. It is a fixed-length character array of 50 characters.

## Definition
```c
typedef TCHAR TObjectName[50];
```

## Unicode and ANSI
The Unicode type name is `TObjectNameW` and the ANSI type name is `TObjectNameA`.

## Used By
- [[TObjectInfo]]
