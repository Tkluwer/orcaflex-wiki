---
title: "TWaveScatterBin"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TWaveScatterBin.htm"
source_hash: "8dc022befd839cc876d2c5bc85da9d876b79d772.html"
topics: [struct, wave-scatter, bin]
related_functions: ["C_GetWaveScatterTable"]
---
# TWaveScatterBin

## Purpose
The `TWaveScatterBin` structure represents a regular wave bin, storing the bin value and its bounds.

## Members
| Name | Type | Description |
|------|------|-------------|
| Value | double | The value of the bin as specified in the input data. This is the wave height or wave period of the regular wave. |
| LowerBound | double | The lower bound of the bin. |
| UpperBound | double | The upper bound of the bin. |

## Used By
- [[C_GetWaveScatterTable]]
