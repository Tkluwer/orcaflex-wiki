---
title: "TModeLoadOutputPoint"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TModeLoadOutputPoint.htm"
source_hash: "87337f39b70a621bb5cdfffb1a85d2967f7283b4.html"
topics: ["struct", "modal-analysis", "load", "output-point"]
related_functions: ["../c-api/C_GetModeLoadOutputPoints.md"]
---
# TModeLoadOutputPoint

## Purpose
The `TModeLoadOutputPoint` structure describes a single model load output point. An array of `TModeLoadOutputPoint` structures is returned from a call to `C_GetModeLoadOutputPoints`.

## Members
| Name | Type | Description |
|------|------|-------------|
| Owner | TOrcFxAPIHandle | The object handle of the OrcaFlex line associated with this output point. |
| Arclength | double | The line arclength associated with this output point. |

## Used By
- [[../c-api/C_GetModeLoadOutputPoints.md|C_GetModeLoadOutputPoints]]

## Notes
- Returned as an array, one per mode load output point.
- The `Owner` handle identifies which line the output point belongs to.
