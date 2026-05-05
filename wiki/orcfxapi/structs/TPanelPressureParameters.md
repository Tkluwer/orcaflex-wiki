---
title: "TPanelPressureParameters"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TPanelPressureParameters.htm"
source_hash: "a781bad783bba6a685d7700867f95394400d2012.html"
topics: [struct, panel-pressure, vessel, time-domain]
related_functions: ["C_GetPanelPressureTimeHistory"]
---
# TPanelPressureParameters

## Purpose
The `TPanelPressureParameters` data structure is used to control how time domain panel pressure on a vessel is calculated.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set to `sizeof(TPanelPressureParameters)` before calling a function with a `TPanelPressureParameters` parameter. |
| IncludeHydrostaticPressure | BOOL (IN) | Boolean indicating whether the panel pressure calculation includes the hydrostatic component of water pressure. |
| IncludeDiffractionPressure | BOOL (IN) | Boolean indicating whether the panel pressure calculation includes the diffraction component of water pressure. |
| IncludeRadiationPressure | BOOL (IN) | Boolean indicating whether the panel pressure calculation includes the radiation component of water pressure. |

## Used By
- [[C_GetPanelPressureTimeHistory]]
