---
title: "Error handling"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Errorhandling.htm"
toc_path: "Introduction"
source_hash: "bcd7cf1bd7465d4cff6cea780fa17727850c600a.html"
topics: ["error-handling", "api-fundamentals", "status-codes"]
entities_referenced: ["C_GetLastErrorString"]
concepts_referenced: ["error-handling", "status-codes", "lpStatus"]
related_pages: []
last_ingested: "2026-05-05"
---
# Error handling

## Summary
This page explains the universal error handling mechanism used by all OrcFxAPI functions. Every function shares a common `lpStatus` parameter through which success or failure is communicated. On failure, all function outputs are undefined, and the `C_GetLastErrorString` function can retrieve a human-readable description of the error.

## Key Content

The OrcFxAPI functions all share one common parameter, `lpStatus`, via which the status result for the call is returned. This parameter is the address of an `int` variable (declared by your code) into which a value is stored indicating whether the function call was successful, and if not then the error code detailing the problem. The `C_GetLastErrorString` procedure can be called to obtain a textual description of the error. If the status code indicates that the function call failed, then all function outputs (output parameters and return value) are undefined.

## Cross-References

- C_GetLastErrorString -- referenced but page not yet ingested
