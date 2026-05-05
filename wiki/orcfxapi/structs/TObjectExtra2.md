---
title: "TObjectExtra2"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TObjectExtra2.htm"
source_hash: "7ad52b78a8956132852c599e2d1b385852a13738.html"
topics: [struct, result-specification, environment, line, vessel, 6dbuoy, turbine]
related_functions: ["C_EnumerateVars2", "C_GetStaticResult2", "C_GetTimeHistory2", "C_OpenLinkedStatistics2"]
---
# TObjectExtra2

## Purpose
The `TObjectExtra2` data structure is used to specify where on an object results are required. This is the successor to [[TObjectExtra]], with support for additional result types including disturbance vessel, clearance lines, wings, winches, turbine blades, Morison elements, and frequency domain results.

- For the **environment**: specify which point in the sea results are for and whether results are for the undisturbed sea state or the sea state owing to the presence of a particular disturbance vessel.
- For a **line**: specify End A, End B, touchdown, node number or arclength. For stress component results specify the position within the pipe cross section via `RadialPos` and `Theta`. For clearance results specify a clearance line.
- For a **6D buoy**: if you want results for a particular wing attached to the 6D buoy, specify that wing.
- For a **winch**: if you want position results, specify the winch connection point.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set to `sizeof(TObjectExtra2)` before calling a function with a `TObjectExtra2` parameter. |
| EnvironmentPos | TVector | Used for environment results. A position in global coordinates at which results such as Surface Elevation, X Velocity etc. are given. |
| LinePoint | int | Used for line, turbine, or Morison element (of vessel/6D buoy) results. One of: `ptEndA` (end A of line/turbine), `ptEndB` (end B of line/turbine), `ptTouchdown` (line touchdown point — not for turbine or Morison element), `ptNodeNum` (point specified by `NodeNum` — not for turbine or Morison element), `ptArcLength` (point specified by `ArcLength`). |
| NodeNum | int | Used for line results when `LinePoint` is `ptNodeNum`. Set to the node number. Nodal results are for this node; segment results are for the following segment (or preceding segment if it is the last node). |
| ArcLength | double | Used for line, turbine or Morison element when `LinePoint` is `ptArcLength`. Nodal results are for the nearest node; segment results are for the segment containing this arclength. If exactly at boundary between segments n and n+1, segment results are for segment n+1. |
| RadialPos | int | Used for line stress results requiring cross-section position. One of `rpInner`, `rpOuter`, `rpMid`, or `rpSpecified` (requires `r` to be set). |
| Theta | double | Used for line stress results requiring cross-section position. The angle in degrees from the line's local x-axis measured towards the line's local y-axis. |
| WingName | LPCTSTR | Used for wing results on a 6D buoy. Set to the name of the wing. Set to `NULL` otherwise. Required for results variables beginning with "Wing" (e.g. "Wing lift", "Wing drag", "Wing X"). |
| ClearanceLineName | LPCTSTR | Used for line/turbine clearance results. If `NULL`, clearances are from all other lines. If set to a line name, clearances are from that named line. |
| WinchConnectionPoint | int | Used for winch position results. 1-based integer in range 1 to number of winch connections. |
| RigidBodyPos | TVector | Used for position/velocity/acceleration results for 6D buoys or vessels. A position in the local coordinate system of the object. |
| ExternalResultText | LPCTSTR | Used for passing user-specified parameters when requesting external result from an external function. Otherwise set to `NULL`. |
| DisturbanceVesselName | LPCTSTR | Used for environment elevation/velocity/acceleration results. If `NULL`, results are for the undisturbed sea state; otherwise results include disturbance from the named vessel. |
| SupportIndex | int | Used for supports results. The 1-based index of the support for which results are requested. |
| SupportedLineName | LPCTSTR | Used for supports results. Set to `NULL` to request results over all supported lines, or to the name of a supported line. Set to `NULL` if the result variable is not dependent on the supported line. |
| BladeIndex | int | Used for individual turbine blade results. The 1-based index of the blade. |
| ElementIndex | int | Used for individual Morison element results of a vessel or 6D buoy. The 1-based index of the element. |
| SeaSurfaceScalingFactor | double | Used for air gap results for a vessel. |
| FrequencyDomainSolveType | int | Following a frequency-domain analysis at low frequency, combined linearisation solution frequencies. One of `fdstLatest`, `fdstWaveFrequency`, or `fdstLowFrequency`. If `fdstLatest`: wave frequency results for wave frequency solve, low frequency results for low frequency solve, and low frequency results for combined linearisation. |
| r | double | The specified radius value, used only when `RadialPos` is `rpSpecified`. |

## Unicode and ANSI
The Unicode structure name is `TObjectExtra2W` and the ANSI structure name is `TObjectExtra2A`.

## Used By
- [[C_EnumerateVars2]]
- [[C_GetStaticResult2]]
- [[C_GetTimeHistory2]]
- [[C_OpenLinkedStatistics2]]
