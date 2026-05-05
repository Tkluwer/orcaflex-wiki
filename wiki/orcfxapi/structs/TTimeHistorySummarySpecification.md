---
title: "TTimeHistorySummarySpecification"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TTimeHistorySummarySpecification.htm"
source_hash: "602685bd84770a15bdd3c01530b512c2aa51e9b5.html"
topics: [struct, time-history, summary, spectral-density]
related_functions: ["C_CreateTimeHistorySummary2"]
---
# TTimeHistorySummarySpecification

## Purpose
The `TTimeHistorySummarySpecification` structure is used to pass calculation options to `C_CreateTimeHistorySummary2`.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set to `sizeof(TTimeHistorySummarySpecification)` before calling `C_CreateTimeHistorySummary2`. |
| SpectralDensityFundamentalFrequency | double | Specifies the minimum, or fundamental, frequency of the spectral density calculation. This member is only used for spectral density results. |

## Used By
- [[C_CreateTimeHistorySummary2]]
