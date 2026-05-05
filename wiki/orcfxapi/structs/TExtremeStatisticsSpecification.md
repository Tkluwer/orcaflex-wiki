---
title: "TExtremeStatisticsSpecification"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TExtremeStatisticsSpecification.htm"
source_hash: "fd4262edcda4d6de76873626cbac5715780c5a02.html"
topics: ["struct", "extreme", "statistics", "specification"]
related_functions: ["../c-api/C_FitExtremeStatistics.md", "../c-api/C_CalculateExtremeStatisticsExcessesOverThreshold.md"]
---
# TExtremeStatisticsSpecification

## Purpose
`TExtremeStatisticsSpecification` specifies the extreme value statistical model to be fitted to the time history.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set this member to `sizeof(TExtremeStatisticsSpecification)` before calling a function with `TExtremeStatisticsSpecification` as a parameter. |
| Distribution | int | Specifies the statistical distribution. Can be `evdRayleigh`, `evdWeibull` or `evdGPD`. |
| ExtremesToAnalyse | int | Can be either `exUpperTail` or `exLowerTail`. |
| Threshold | double | The threshold used by the peaks over threshold declustering algorithm. Only used for the `evdWeibull` and `evdGPD` distributions. |
| DeclusterPeriod | double | The decluster period used by the peaks over threshold declustering algorithm. Zero means no declustering. A positive value means runs declustering with the specified run length. `OrcinaDefaultReal()` means declustering based on mean up-crossings (or down-crossings for lower tail). Only used for the `evdWeibull` and `evdGPD` distributions. |

## Used By
- [[../c-api/C_FitExtremeStatistics.md|C_FitExtremeStatistics]]
- [[../c-api/C_CalculateExtremeStatisticsExcessesOverThreshold.md|C_CalculateExtremeStatisticsExcessesOverThreshold]]

## Notes
- Three distribution types available: Rayleigh, Weibull, and GPD (Generalised Pareto Distribution).
- `Threshold` and `DeclusterPeriod` are only for Weibull and GPD distributions.
- DeclusterPeriod values: 0 = no declustering, positive = runs declustering, `OrcinaDefaultReal()` = mean crossing based.
