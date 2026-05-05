---
title: "C_CreateDiffraction"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_CreateDiffraction(TOrcFxAPIHandle *lpDiffractionHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_CreateDiffraction.htm"
source_hash: "3e600d26cc62eb4a0c4146d327845c5d0708d7fb.html"
topics: ["diffraction", "create"]
related_functions: ["C_CalculateDiffraction.md", "C_DestroyDiffraction.md", "C_LoadDiffractionData.md", "C_SaveDiffractionData.md", "C_GetDiffractionOutput.md", "C_SaveDiffractionResults.md", "C_LoadDiffractionResults.md"]
---
# C_CreateDiffraction

## Signature
```c
void C_CreateDiffraction(
    TOrcFxAPIHandle *lpDiffractionHandle,
    int *lpStatus
);
```

## Description
`C_CreateDiffraction` is used to create a new OrcaWave diffraction analysis object prior to performing a diffraction analysis. A typical sequence of calls is as follows:

1. Call `C_CreateDiffraction` to obtain a handle to a new diffraction analysis object.
2. Optionally call `C_LoadDiffractionData` if you wish to open an existing data file.
3. Set or modify the diffraction input data.
4. Optionally call `C_SaveDiffractionData` if you wish to save the data to file.
5. Call `C_CalculateDiffraction` to perform the diffraction calculation.
6. Optionally call `C_GetDiffractionOutput` to query the results.
7. Optionally call `C_SaveDiffractionResults` if you wish to save the results to file.
8. Finally, call `C_DestroyDiffraction` to dispose of the resources associated with the handle.

Another common usage scenario is to query the results from an existing results file:

1. Call `C_CreateDiffraction` to obtain a handle to a new diffraction analysis object.
2. Call `C_LoadDiffractionResults` to open an existing results file.
3. Call `C_GetDiffractionOutput` to query the results.
4. Finally, call `C_DestroyDiffraction` to dispose of the resources associated with the handle.

### Setting the data
The data items required for a diffraction calculation are set in the same way as data items are set for model objects. Use the functions `C_SetDataInteger`, `C_SetDataDouble`, or `C_SetDataString` to set the data item values. The data item names are obtained from OrcaWave by selecting the data item of interest and pressing F7 or opening the popup menu and selecting the 'data names' option.

Data items in tables (for example `WaveHeading`) require an index value for each row, the first row has an index of 1. To set indexed data you must first set the table size by calling `C_SetDataInteger` with the data name of the count variable for that table.

Some indexed data items have their own associated table data. To access these data you need to first select the relevant row in the parent table and then subsequent calls to the associated data items will apply to this selected object. For example, for body data, call `C_SetDataString` to set the data item `SelectedBody` with the name of the body you want to edit the data for. Equivalently, you may call `C_SetDataInteger` to set the data item `SelectedBodyIndex` with the index of the required body.

The data-setting functions have corresponding data-getting functions: `C_GetDataInteger`, `C_GetDataDouble`, and `C_GetDataString`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| lpDiffractionHandle | TOrcFxAPIHandle* | OUT | Pointer to a `TOrcFxAPIHandle` variable in which the handle to the new diffraction analysis object is returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_CalculateDiffraction.md]] -- performs the diffraction calculation
- [[C_DestroyDiffraction.md]] -- destroys the diffraction object
- [[C_LoadDiffractionData.md]] -- loads diffraction data from file
- [[C_SaveDiffractionData.md]] -- saves diffraction data to file
- [[C_GetDiffractionOutput.md]] -- retrieves diffraction results
- [[C_SaveDiffractionResults.md]] -- saves diffraction results to file
- [[C_LoadDiffractionResults.md]] -- loads existing diffraction results file
