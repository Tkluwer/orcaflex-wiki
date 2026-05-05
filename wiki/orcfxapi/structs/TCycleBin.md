---
title: "TCycleBin"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TCycleBin.htm"
source_hash: "6cb38b706ea0bcbdd27ac09119d35582d1635386.html"
topics: ["struct", "histogram", "cycle", "fatigue"]
related_functions: ["../c-api/C_CreateCycleHistogramBins.md", "../c-api/C_DestroyCycleHistogramBins.md"]
---
# TCycleBin

## Purpose
The `TCycleBin` structure represents a histogram bin.

## Members
| Name | Type | Description |
|------|------|-------------|
| Value | double | The upper end point of the bin. The lower end point is defined as the upper end point of the previous bin. The lower end point of the first bin is zero. |
| Count | double | The number of cycles in this bin. Note that this value need not be an integer because it is calculated by dividing the number of half cycles by two. Thus, if there are an odd number of half cycles in this bin, then this value will not be an integer. |

## Used By
- [[../c-api/C_CreateCycleHistogramBins.md|C_CreateCycleHistogramBins]]
- [[../c-api/C_DestroyCycleHistogramBins.md|C_DestroyCycleHistogramBins]]

## Notes
- Bin boundaries are defined by the `Value` field representing the upper end point. The first bin starts at zero.
- `Count` is calculated as half-cycles divided by two, so it may be non-integer.
