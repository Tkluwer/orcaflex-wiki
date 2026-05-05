---
title: "TObjectExtra"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TObjectExtra.htm"
source_hash: "42703ef0ae5a152e0b8e3eff37db0b799cb22ac1.html"
topics: [struct, result-specification, deprecated]
related_functions: ["C_EnumerateVars", "C_GetStaticResult", "C_GetTimeHistory", "C_OpenLinkedStatistics"]
---
# TObjectExtra

## Purpose
The `TObjectExtra` data structure is used to specify where on an object results are required. For the environment you need to specify which point in the sea results are for. For a line you specify either End A, End B, Touchdown, the node number or the arclength.

**Note:** `TObjectExtra` has been superseded by [[TObjectExtra2]].

## Members
| Name | Type | Description |
|------|------|-------------|
| EnvironmentPos | TVector | See the `EnvironmentPos` member of [[TObjectExtra2]]. |
| LinePoint | int | See the `LinePoint` member of [[TObjectExtra2]]. |
| NodeNum | int | See the `NodeNum` member of [[TObjectExtra2]]. |
| ArcLength | double | See the `ArcLength` member of [[TObjectExtra2]]. |
| RadialPos | int | See the `RadialPos` member of [[TObjectExtra2]]. |
| Theta | double | See the `Theta` member of [[TObjectExtra2]]. |

## Used By
- [[C_EnumerateVars]]
- [[C_GetStaticResult]]
- [[C_GetTimeHistory]]
- [[C_OpenLinkedStatistics]]
