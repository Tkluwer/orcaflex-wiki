---
title: "TObjectInfo"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TObjectInfo.htm"
source_hash: "68586c14557e9eceef6c0571842b70ad901bf0f1.html"
topics: [struct, object-info, handle]
related_functions: ["C_ObjectCalled", "EnumerateObjectsProc"]
---
# TObjectInfo

## Purpose
The `TObjectInfo` data structure holds information about an OrcaFlex object, including its handle, type, and name.

## Members
| Name | Type | Description |
|------|------|-------------|
| ObjectHandle | TOrcFxAPIHandle | The handle of the object. This is used to identify the object when calling OrcFxAPI functions. |
| ObjectType | int | The type of the object. One of the object type constants defined in `OrcFxAPI.h` (e.g. `otVessel` for a vessel). |
| ObjectName | TObjectName | The name of the object. |

## Unicode and ANSI
The Unicode structure name is `TObjectInfoW` and the ANSI structure name is `TObjectInfoA`.

## Used By
- [[C_ObjectCalled]]
- [[EnumerateObjectsProc]]
