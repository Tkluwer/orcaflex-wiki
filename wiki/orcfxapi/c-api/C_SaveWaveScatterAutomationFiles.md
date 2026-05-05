---
title: "C_SaveWaveScatterAutomationFiles"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SaveWaveScatterAutomationFiles(TOrcFxAPIHandle WaveScatterHandle, const TWaveScatterAutomationSpecification *lpSpecification, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SaveWaveScatterAutomationFiles.htm"
source_hash: "4224ebf6eba09a339d082317332d74cdc4642ecb.html"
topics: [save, wave-scatter, automation, file-output]
related_functions: ["C_GetWaveScatterTable.md", "C_CreateWaveScatter.md", "TWaveScatterAutomationSpecification.md"]
---
# C_SaveWaveScatterAutomationFiles

## Signature
```c
void C_SaveWaveScatterAutomationFiles(
    TOrcFxAPIHandle WaveScatterHandle,
    const TWaveScatterAutomationSpecification *lpSpecification,
    int *lpStatus
);
```

## Description
`C_SaveWaveScatterAutomationFiles` saves the automation files related to a wave scatter analysis.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| WaveScatterHandle | TOrcFxAPIHandle | IN | The wave scatter handle returned by `C_CreateWaveScatter`. |
| lpSpecification | const TWaveScatterAutomationSpecification* | IN | Points to a `TWaveScatterAutomationSpecification` variable which specifies the wave scatter automation file names. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[C_GetWaveScatterTable.md]] -- get the wave scatter table
- [[TWaveScatterAutomationSpecification.md]] -- automation specification struct
