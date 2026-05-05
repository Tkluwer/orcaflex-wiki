---
title: "TOrcFxAPIHandle"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TOrcFxAPIHandle.htm"
source_hash: "7cb6197b483b73d2de629b1a7a3ecf81f2ee1a1b.html"
topics: [struct, handle, opaque-type]
related_functions: []
---
# TOrcFxAPIHandle

## Purpose
`TOrcFxAPIHandle` is an opaque handle type used to identify objects throughout the OrcFxAPI. The internal implementation is hidden from the API user.

## Definition
```c
struct TOrcFxAPIHandleImpl;
typedef struct TOrcFxAPIHandleImpl *TOrcFxAPIHandle;
```

## Notes
This is an opaque pointer type. Users should not dereference or manipulate it directly. Handles are used as identifiers when calling API functions that operate on OrcaFlex objects.
