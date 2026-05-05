---
title: "TModeLoad"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TModeLoad.htm"
source_hash: "4182d4bf83c61ee790fd713df44be63982901dc6.html"
topics: ["struct", "modal-analysis", "load", "mode"]
related_functions: ["../c-api/C_GetModeLoad.md"]
---
# TModeLoad

## Purpose
The `TModeLoad` structure describes the model load at a single mode load output point. An array of `TModeLoad` structures is returned from a call to `C_GetModeLoad`.

## Members
| Name | Type | Description |
|------|------|-------------|
| Force | TVector | The three components of translational mode load: x-shear, y-shear and tension. |
| Moment | TVector | The three components of rotational mode load: x-bend moment, y-bend moment and torque. |

## Used By
- [[../c-api/C_GetModeLoad.md|C_GetModeLoad]]

## Notes
- `Force` components represent the translational loads (shear in x and y, tension in axial direction).
- `Moment` components represent the rotational loads (bend moment in x and y, torque about axial direction).
- Returned as an array, one per mode load output point.
