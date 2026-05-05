---
title: "C_DestroyWaveScatter"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_DestroyWaveScatter(TOrcFxAPIHandle WaveScatterHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_DestroyWaveScatter.htm"
source_hash: "7a776fb4eb33ca4fa8978ddd2cdab0912a209b53.html"
topics: ["wave-scatter", "destroy"]
related_functions: ["C_CreateWaveScatter.md"]
---
# C_DestroyWaveScatter

## Signature
```c
void C_DestroyWaveScatter(
    TOrcFxAPIHandle WaveScatterHandle,
    int *lpStatus
);
```

## Description
`C_DestroyWaveScatter` disposes of the resources associated with a wave scatter analysis object.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| WaveScatterHandle | TOrcFxAPIHandle | IN | The handle of the wave scatter analysis object to destroy. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_CreateWaveScatter.md]] -- creates a wave scatter analysis object
