---
title: "C_CreateWaveScatter"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_CreateWaveScatter(TOrcFxAPIHandle *lpWaveScatterHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_CreateWaveScatter.htm"
source_hash: "2ae95ea4ddcd4654e95c0b0d13953fadf7bb73b9.html"
topics: ["wave-scatter", "create"]
related_functions: ["C_DestroyWaveScatter.md", "C_GetWaveScatterTable.md", "C_LoadWaveScatter.md", "C_SaveWaveScatter.md", "C_SaveWaveScatterAutomationFiles.md"]
---
# C_CreateWaveScatter

## Signature
```c
void C_CreateWaveScatter(
    TOrcFxAPIHandle *lpWaveScatterHandle,
    int *lpStatus
);
```

## Description
`C_CreateWaveScatter` is used to create a new OrcaFlex wave scatter analysis object prior to performing a wave scatter analysis.

A typical sequence of calls is as follows:

1. Call `C_CreateWaveScatter` to obtain a handle to a new wave scatter analysis object.
2. Optionally call `C_LoadWaveScatter` if you wish to open an existing OrcaFlex wave scatter data file.
3. Set or modify the wave scatter analysis data.
4. Call `C_GetWaveScatterTable` to obtain the regular wave scatter table.
5. Call `C_SaveWaveScatterAutomationFiles` to save automation files related to the regular wave scatter table.
6. Optionally call `C_SaveWaveScatter` if you wish to save a wave scatter data file.
7. Finally, call `C_DestroyWaveScatter` to dispose of the resources associated with the handle.

### Setting the wave scatter analysis data
The data items required for a wave scatter analysis are set in the same way as data items are set for model objects. Use the functions `C_SetDataInteger`, `C_SetDataDouble`, or `C_SetDataString` to set the data item values. The data item names are obtained from the Wave Scatter Analysis data form by selecting the data item of interest and pressing F7 or opening the popup menu and selecting the 'data names' option.

Data items in tables require an index value for each row, the first row has an index of 1. To set indexed data you must first set the table size by calling `C_SetDataInteger` with the data name of the count variable for that table.

The data-setting functions have corresponding data-getting functions: `C_GetDataInteger`, `C_GetDataDouble`, and `C_GetDataString`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| lpWaveScatterHandle | TOrcFxAPIHandle* | OUT | Pointer to a `TOrcFxAPIHandle` variable in which the handle to the new wave scatter object is returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_DestroyWaveScatter.md]] -- destroys the wave scatter object
- [[C_GetWaveScatterTable.md]] -- gets the regular wave scatter table
- [[C_LoadWaveScatter.md]] -- loads an existing wave scatter data file
- [[C_SaveWaveScatter.md]] -- saves a wave scatter data file
- [[C_SaveWaveScatterAutomationFiles.md]] -- saves automation files
