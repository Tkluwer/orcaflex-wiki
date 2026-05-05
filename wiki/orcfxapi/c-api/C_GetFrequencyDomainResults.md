---
title: "C_GetFrequencyDomainResults"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetFrequencyDomainResults(TOrcFxAPIHandle ObjectHandle, const TObjectExtra2 *lpObjectExtra, int VarID, TFrequencyDomainResults *lpValue, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetFrequencyDomainResults.htm"
source_hash: "e504ba3b3429c84e62637f0c17580aff82ab380e.html"
topics: [c-api, frequency-domain, results]
related_functions: ["C_GetFrequencyDomainMPM.md", "C_GetFrequencyDomainResultsFromProcess.md", "C_GetFrequencyDomainResultsProcess.md", "C_GetVarID.md"]
---
# C_GetFrequencyDomainResults

## Signature
```c
void C_GetFrequencyDomainResults(
    TOrcFxAPIHandle ObjectHandle,
    const TObjectExtra2 *lpObjectExtra,
    int VarID,
    TFrequencyDomainResults *lpValue,
    int *lpStatus
);
```

## Description
Call `C_GetFrequencyDomainResults` to extract frequency domain results. The model must use the frequency domain dynamics solution method and be in the simulation complete state.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object for which you want frequency domain results. |
| lpObjectExtra | const TObjectExtra2* | IN | Points to a `TObjectExtra2` variable which specifies additional information, e.g. where on the object results are required. Can be `NULL` if no additional information is needed. |
| VarID | int | IN | Specifies the OrcaFlex variable for which the time history results are requested. Call `C_GetVarID` to obtain a `VarID` from a variable name. |
| lpValue | TFrequencyDomainResults* | OUT | Points to a `TFrequencyDomainResults` variable in which the frequency domain results will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Results are returned via `lpValue`, and status via `lpStatus`. |

## Notes
The Unicode function name is `C_GetFrequencyDomainResultsW` and the ANSI function name is `C_GetFrequencyDomainResultsA`.

## See Also
- [[C_GetFrequencyDomainMPM.md]] -- calculates the most probable maximum from frequency domain results
- [[C_GetFrequencyDomainResultsFromProcess.md]] -- obtains frequency domain results from a process
- [[C_GetFrequencyDomainResultsProcess.md]] -- extracts frequency domain results as a process
- [[C_GetVarID.md]] -- obtains a VarID from a variable name
- [[TFrequencyDomainResults.md]] -- structure containing frequency domain results
