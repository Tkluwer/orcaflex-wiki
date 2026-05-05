---
title: "C_GetWaveScatterTable"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetWaveScatterTable(TOrcFxAPIHandle WaveScatterHandle, TWaveScatterBin *lpTbins, TWaveScatterBin *lpHbins, double *lpOccurrences, double *lpTotalProbability, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetWaveScatterTable.htm"
source_hash: "fd54eeff9fc820294c0f0bfc1ab9ed4d0849fc3a.html"
topics: [c-api, wave-scatter, table]
related_functions: ["C_SaveWaveScatterAutomationFiles.md", "C_CreateWaveScatter.md"]
---
# C_GetWaveScatterTable

## Signature
```c
void C_GetWaveScatterTable(
    TOrcFxAPIHandle WaveScatterHandle,
    TWaveScatterBin *lpTbins,
    TWaveScatterBin *lpHbins,
    double *lpOccurrences,
    double *lpTotalProbability,
    int *lpStatus
);
```

## Description
`C_GetWaveScatterTable` obtains the regular wave scatter table.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| WaveScatterHandle | TOrcFxAPIHandle | IN | The wave scatter handle returned by [[C_CreateWaveScatter.md]]. |
| lpTbins | TWaveScatterBin* | OUT | Points to an array of `TWaveScatterBin` of length `TbinCount`, the number of period bins specified in the data. The function populates the array with details of each period bin. |
| lpHbins | TWaveScatterBin* | OUT | Points to an array of `TWaveScatterBin` of length `HbinCount`, the number of height bins specified in the data. The function populates the array with details of each height bin. |
| lpOccurrences | double* | OUT | Points to an array of `double` of length `TbinCount * HbinCount`. The function populates the array with the number of occurrences for each bin. The array has period as the major index. The bin with period index `i` and height index `j` therefore has linear index `i * HbinCount + j`. |
| lpTotalProbability | double* | OUT | Points to a variable in which the total probability covered by the regular wave bins will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Wave scatter table data is returned via the output parameters, and status via `lpStatus`. |

## Notes
The Unicode function name is `C_GetWaveScatterTableW` and the ANSI function name is `C_GetWaveScatterTableA`.

## See Also
- [[C_SaveWaveScatterAutomationFiles.md]] -- saves wave scatter automation files
- [[C_CreateWaveScatter.md]] -- creates a wave scatter object
