---
title: "TGraphCurve"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TGraphCurve.htm"
source_hash: "f3cabdf6e48c5c36de11d3831cf0307421c67eb2.html"
topics: ["struct", "graph", "curve", "spectral"]
related_functions: ["../c-api/C_GetFrequencyDomainSpectralDensityGraph.md", "../c-api/C_GetSpectralResponseGraph.md", "../c-api/C_GetFrequencyDomainSpectralDensityGraphFromProcess.md", "../c-api/C_GetFrequencyDomainSpectralResponseGraphFromProcess.md"]
---
# TGraphCurve

## Purpose
The `TGraphCurve` structure is used to store the contents of a graph curve.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set this member to `sizeof(TGraphCurve)` before calling a function with a `TGraphCurve` parameter. |
| lpX | double * | Points to a block of memory where the X values for the curve are returned. It is the caller's responsibility to allocate (and deallocate) this memory. |
| lpY | double * | Points to a block of memory where the Y values for the curve are returned. Memory should be allocated and deallocated in the same way as `lpX`. |

## Used By
- [[../c-api/C_GetFrequencyDomainSpectralDensityGraph.md|C_GetFrequencyDomainSpectralDensityGraph]]
- [[../c-api/C_GetSpectralResponseGraph.md|C_GetSpectralResponseGraph]]
- [[../c-api/C_GetFrequencyDomainSpectralDensityGraphFromProcess.md|C_GetFrequencyDomainSpectralDensityGraphFromProcess]]
- [[../c-api/C_GetFrequencyDomainSpectralResponseGraphFromProcess.md|C_GetFrequencyDomainSpectralResponseGraphFromProcess]]

## Notes
- The caller is responsible for memory allocation and deallocation of the `lpX` and `lpY` arrays.
- To determine the required memory size, call the respective graph function with `NULL` as the `lpGraph` parameter and use the value returned in `lpNumOfGraphPoints`.
