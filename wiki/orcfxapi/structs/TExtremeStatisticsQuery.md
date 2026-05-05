---
title: "TExtremeStatisticsQuery"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TExtremeStatisticsQuery.htm"
source_hash: "eb69bcc1ae373d16e779b7d947c4d984993dc5ef.html"
topics: ["struct", "extreme", "statistics", "query"]
related_functions: ["../c-api/C_QueryExtremeStatistics.md"]
---
# TExtremeStatisticsQuery

## Purpose
`TExtremeStatisticsQuery` specifies the query parameters for a call to `C_QueryExtremeStatistics`.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set this member to `sizeof(TExtremeStatisticsQuery)` before calling a function with `TExtremeStatisticsQuery` as a parameter. |
| StormDurationHours | double | The storm duration, or return period, for which the return level, most probable extreme value etc. are reported. |
| RiskFactor | double | Specifies the risk factor, as a percentage. The risk factor is the probability of exceeding (or falling below, for lower tail) the estimated extreme value. Only used for the `evdRayleigh` distribution. |
| ConfidenceLevel | double | Specifies the confidence level, as a percentage, for the confidence interval. Used to determine the `ConfidenceInterval` member of `TExtremeStatisticsOutput`. Only used for the `evdWeibull` and `evdGPD` distributions. |

## Used By
- [[../c-api/C_QueryExtremeStatistics.md|C_QueryExtremeStatistics]]

## Notes
- `RiskFactor` is a percentage and only used with `evdRayleigh` distribution.
- `ConfidenceLevel` is a percentage and only used with `evdWeibull` and `evdGPD` distributions.
