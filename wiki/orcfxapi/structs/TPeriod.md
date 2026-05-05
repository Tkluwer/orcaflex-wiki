---
title: "TPeriod"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TPeriod.htm"
source_hash: "8cb3b2ef6442723820350c4a194169946547e49d.html"
topics: [struct, period, time, results]
related_functions: ["C_GetNumOfSamples", "C_GetRangeGraph4", "C_GetSampleTimes", "C_GetTimeHistory2", "C_OpenLinkedStatistics2"]
---
# TPeriod

## Purpose
The `TPeriod` data structure specifies the period of an OrcaFlex simulation. It corresponds to the period data on the OrcaFlex results page.

## Members
| Name | Type | Description |
|------|------|-------------|
| PeriodNum | int | Specifies which period to use. Can be: a numbered stage (0 = build-up, 1 = first stage, etc.), `pnSpecifiedPeriod` (period specified by FromTime/ToTime), `pnLatestWave` (latest wave period), `pnWholeSimulation` (entire simulation), `pnStaticState` (static state results), or `pnInstantaneousValue` (single value at current simulation time). |
| Unused | int | Ignored. |
| FromTime | double | Only used when `PeriodNum` is `pnSpecifiedPeriod`. The start time of the period. For collated results, `OrcinaDefaultReal()` can be used to mean the first sample of the first model in the restart chain. |
| ToTime | double | Only used when `PeriodNum` is `pnSpecifiedPeriod`. The finish time of the period. For collated results, `OrcinaDefaultReal()` can be used to mean the last sample of the last model in the restart chain. |

## Notes
- Period constants such as `pnSpecifiedPeriod`, `pnLatestWave`, `pnWholeSimulation`, `pnStaticState`, and `pnInstantaneousValue` are defined in `OrcFxAPI.h`.

## Used By
- [[C_GetNumOfSamples]]
- [[C_GetRangeGraph4]]
- [[C_GetSampleTimes]]
- [[C_GetTimeHistory2]]
- [[C_OpenLinkedStatistics2]]
