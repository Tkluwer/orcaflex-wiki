---
title: "TInterval"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TInterval.htm"
source_hash: "961cec55281885b9794c07d96ac08f4fef9146bf.html"
topics: ["struct", "interval", "bounds"]
related_functions: []
---
# TInterval

## Purpose
The `TInterval` structure represents the lower and upper limits of an interval.

## Members
| Name | Type | Description |
|------|------|-------------|
| Lower | double | The lower limit of the interval. |
| Upper | double | The upper limit of the interval. |

## Used By
- [[TExtremeStatisticsOutput.md|TExtremeStatisticsOutput]]

## Notes
- A simple utility structure representing a numeric interval with lower and upper bounds.
- Used primarily within `TExtremeStatisticsOutput` for confidence intervals.
