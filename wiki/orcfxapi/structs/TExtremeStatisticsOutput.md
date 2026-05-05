---
title: "TExtremeStatisticsOutput"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TExtremeStatisticsOutput.htm"
source_hash: "081f570a295991caa73748a56d8134782640a825.html"
topics: ["struct", "extreme", "statistics", "return-level"]
related_functions: ["../c-api/C_QueryExtremeStatistics.md"]
---
# TExtremeStatisticsOutput

## Purpose
`TExtremeStatisticsOutput` contains the results from a call to `C_QueryExtremeStatistics`.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set this member to `sizeof(TExtremeStatisticsOutput)` before calling a function with `TExtremeStatisticsOutput` as a parameter. |
| MostProbableExtremeValue | double | The most probable extreme value associated with the `StormDurationHours` member of `TExtremeStatisticsQuery`. Commonly known as the MPM. Only used for the `evdRayleigh` distribution. |
| ExtremeValueWithRiskFactor | double | The extreme value associated with the `StormDurationHours`, with probability of occurrence specified by the `RiskFactor` member of `TExtremeStatisticsQuery`. Only used for the `evdRayleigh` distribution. |
| ReturnLevel | double | The point estimate for return level associated with the `StormDurationHours` member of `TExtremeStatisticsQuery`. Only used for the `evdWeibull` and `evdGPD` distributions. |
| ConfidenceInterval | TInterval | The confidence interval associated with the point estimate of return level. The confidence level is specified by `ConfidenceLevel` in `TExtremeStatisticsQuery`. Only used for the `evdWeibull` and `evdGPD` distributions. |
| Sigma | double | The estimated scale parameter of the distribution. Only used for the `evdWeibull` and `evdGPD` distributions. |
| SigmaStdError | double | The standard error of the scale parameter estimate. Only used for the `evdWeibull` and `evdGPD` distributions. |
| Xi | double | The estimated shape parameter of the distribution. Only used for the `evdWeibull` and `evdGPD` distributions. |
| XiStdError | double | The standard error of the shape parameter estimate. Only used for the `evdWeibull` and `evdGPD` distributions. |

## Used By
- [[../c-api/C_QueryExtremeStatistics.md|C_QueryExtremeStatistics]]

## Notes
- If calculation of any values fails, the value is set to `OrcinaNullReal`.
- Different members are used depending on the distribution type (Rayleigh vs. Weibull/GPD).
