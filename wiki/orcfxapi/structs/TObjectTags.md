---
title: "TObjectTags"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TObjectTags.htm"
source_hash: "adb5c1049879e4e21d3786337162140904b20eee.html"
topics: [struct, tags, object-metadata]
related_functions: ["C_DestroyTags", "C_GetTags"]
---
# TObjectTags

## Purpose
`TObjectTags` is a structure containing all the tags for an object. Tags are name-value pairs associated with an OrcaFlex object.

## Members
| Name | Type | Description |
|------|------|-------------|
| Count | int | The number of tags. |
| lpNames | LPCTSTR* | An array of length `Count` containing the tag names. |
| lpValues | LPCTSTR* | An array of length `Count` containing the tag values. |

## Unicode and ANSI
The Unicode type name is `TObjectTagsW` and the ANSI type name is `TObjectTagsA`.

## Used By
- [[C_DestroyTags]]
- [[C_GetTags]]
