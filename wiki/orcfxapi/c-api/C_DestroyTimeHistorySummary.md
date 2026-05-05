---
title: "C_DestroyTimeHistorySummary"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_DestroyTimeHistorySummary(TOrcFxAPIHandle TimeHistorySummaryHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_DestroyTimeHistorySummary.htm"
source_hash: "e9b4b6d16fcde50add165131817b52a88efbe2e4.html"
topics: ["results", "time-history", "summary", "destroy"]
related_functions: ["C_CreateTimeHistorySummary2.md", "C_GetTimeHistorySummaryValues.md"]
---
# C_DestroyTimeHistorySummary

## Signature
```c
void C_DestroyTimeHistorySummary(
    TOrcFxAPIHandle TimeHistorySummaryHandle,
    int *lpStatus
);
```

## Description
`C_DestroyTimeHistorySummary` is called to tidy up memory allocated by a call to `C_CreateTimeHistorySummary2`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| TimeHistorySummaryHandle | TOrcFxAPIHandle | IN | The time history summary handle returned by a successful call to `C_CreateTimeHistorySummary2`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_CreateTimeHistorySummary2.md]] -- creates a time history summary
- [[C_GetTimeHistorySummaryValues.md]] -- retrieves summary values
