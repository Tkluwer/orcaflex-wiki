---
title: "TTimeSeriesStatistics"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TTimeSeriesStatistics.htm"
source_hash: "bc33903b79483863f04d94ac103a0b4bf45d59ec.html"
topics: [struct, statistics, time-series, spectral-moments]
related_functions: ["C_CalculateTimeSeriesStatistics", "C_CalculateLinkedStatisticsTimeSeriesStatistics"]
---
# TTimeSeriesStatistics

## Purpose
The `TTimeSeriesStatistics` structure is used to store summary statistics for a regularly sampled time series. This information is returned from `C_CalculateTimeSeriesStatistics` or `C_CalculateLinkedStatisticsTimeSeriesStatistics`.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set to `sizeof(TTimeSeriesStatistics)` before calling `C_CalculateTimeSeriesStatistics` or `C_CalculateLinkedStatisticsTimeSeriesStatistics`. |
| Mean | double | The arithmetic mean of the time series. |
| StdDev | double | The population standard deviation, sigma, of the time series. |
| m0 | double | The zeroth spectral moment, calculated as m0 = sigma^2. |
| m2 | double | The second spectral moment, calculated as m2 = m0 / Tz^2. |
| m4 | double | The fourth spectral moment, calculated as m4 = m2 / Tc^2. |
| Tz | double | The mean up-crossing period of the time series, calculated by analysing the mean up-crossings. |
| Tc | double | The mean crest period of the time series, calculated by analysing the crests (peaks). |
| Bandwidth | double | The spectral bandwidth parameter epsilon, calculated as epsilon = sqrt(1 - Tc^2 / Tz^2). |
| RMS | double | The root mean square of the time series. |

## Notes
The `m2`, `m4`, `Tz`, `Tc` and `Bandwidth` members may be ill-defined if either no mean up-crossings or no crests are present in the time series. Such ill-defined values are set to `OrcinaNullReal()`.

## Used By
- [[C_CalculateTimeSeriesStatistics]]
- [[C_CalculateLinkedStatisticsTimeSeriesStatistics]]
