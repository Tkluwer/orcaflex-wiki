---
title: "TDLLVersion"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TDLLVersion.htm"
source_hash: "21fb5211381dca6fe2bb9ac0cfe0d7b7b56131b2.html"
topics: ["struct", "string", "version", "dll"]
related_functions: ["../c-api/C_GetDLLVersion.md"]
---
# TDLLVersion

## Purpose
`TDLLVersion` is a string representing the version of the DLL.

## Members
`typedef TCHAR TDLLVersion[16];`

This is a fixed-length character array of 16 TCHAR elements. It is not a struct with named members but a typedef for a string buffer.

## Used By
- [[../c-api/C_GetDLLVersion.md|C_GetDLLVersion]]

## Notes
- Unicode and ANSI: The Unicode type name is `TDLLVersionW` and the ANSI type name is `TDLLVersionA`.
- Fixed length of 16 TCHAR elements.
