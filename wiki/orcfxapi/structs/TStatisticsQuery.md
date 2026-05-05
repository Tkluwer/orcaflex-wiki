---
title: "TStatisticsQuery"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TStatisticsQuery.htm"
source_hash: "34aa347a53e217acd560eaebff781b0ea9653239.html"
topics: [struct, statistics, linked-statistics, query]
related_functions: ["C_QueryLinkedStatistics"]
---
# TStatisticsQuery

## Purpose
The `TStatisticsQuery` data structure stores the results of a call to `C_QueryLinkedStatistics`.

## Members
| Name | Type | Description |
|------|------|-------------|
| StdDev | double | The standard deviation of the main variable (as specified by the `VarID` parameter in `C_QueryLinkedStatistics`). |
| Mean | double | The mean of the main variable. |
| TimeOfMax | double | The simulation time at which the main variable achieves its maximum. |
| ValueAtMax | double | The maximum value of the main variable. |
| LinkedValueAtMax | double | The value of the linked variable (as specified by the `LinkedVarID` parameter in `C_QueryLinkedStatistics`) at `TimeOfMax`. |
| TimeOfMin | double | The simulation time at which the main variable achieves its minimum. |
| ValueAtMin | double | The minimum value of the main variable. |
| LinkedValueAtMin | double | The value of the linked variable at `TimeOfMin`. |

## Used By
- [[C_QueryLinkedStatistics]]
