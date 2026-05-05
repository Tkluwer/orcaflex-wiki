---
title: "Model building: Setting the data"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Modelbuilding,Settingthedata.htm"
toc_path: "Model building"
source_hash: "1502466d6695df3ac71e54892ee3c5a7de840aff.html"
topics: ["model-building", "data-setting", "api-usage", "batch-script"]
entities_referenced: ["C_SetDataDouble", "C_SetDataInteger", "C_SetDataString", "C_GetDataType"]
concepts_referenced: ["model-building", "data-names", "batch-script", "object-data-items"]
related_pages: ["Modelbuilding,Introduction.md", "Modelbuilding,Creatingobjects.md", "Modelbuilding,Morecomplexdata.md", "Modelbuilding,Anexample.md"]
last_ingested: "2026-05-05"
---
# Model building: Setting the data

## Summary
This page explains how to set data on OrcaFlex model objects using the OrcFxAPI. It introduces the three data-setting functions (`C_SetDataDouble`, `C_SetDataInteger`, `C_SetDataString`) that all accept a `lpDataName` string identifying the data item. The page shows how to discover data names from the OrcaFlex UI and provides code examples for setting object names, positions, line section data, and determining data types before setting values.

## Key Content

There a number of different but closely related functions for setting data. They all receive a parameter called `lpDataName` which is a string identifying the data item to be set.

These names are the same names used to assign values in an OrcaFlex batch script. To find out the name of a data item, open the appropriate data form in OrcaFlex, select the data item, and then open (e.g. by right click) the pop-up menu and select the 'data names' option. This displays the data item name which you can then copy+paste into your program.

Once you know the data name you can call one of the functions `C_SetDataDouble`, `C_SetDataInteger` or `C_SetDataString`. Usually you will know which of these functions to call. For example to set the position of an object you would use `C_SetDataDouble`; to set the number of segments in a line section you would use `C_SetDataInteger`; to set the name of an object you would use `C_SetDataString`. Alternatively you can call `C_GetDataType` to find out the type of a particular data item.

## Examples

### Setting the name of an object:

```c
C_SetDataString(ObjectHandle, "Name", 0, "The new name", &Status);
```

### Setting the name of an object in a more general way:

```c
void SetName(TOrcFxAPIHandle ObjectHandle, LPCSTR NewName, int *lpStatus)
{
    C_SetDataString(ObjectHandle, "Name", 0, NewName, lpStatus);
}
```

### Setting the position of a line:

```c
C_SetDataDouble(LineHandle, "EndAX", 0, 100.0, &Status);
C_SetDataDouble(LineHandle, "EndAY", 0, 0.0, &Status);
C_SetDataDouble(LineHandle, "EndAZ", 0, 10.0, &Status);
C_SetDataDouble(LineHandle, "EndBX", 0, 160.0, &Status);
C_SetDataDouble(LineHandle, "EndBY", 0, 30.0, &Status);
C_SetDataDouble(LineHandle, "EndBZ", 0, -15.0, &Status);
```

### Setting the section data of a line:

```c
C_SetDataInteger(LineHandle, "NumberOfSections", 0, 3, &Status);
/* section 1 */
C_SetDataString(LineHandle, "LineType", 1, "LType1", &Status);
C_SetDataDouble(LineHandle, "Length", 1, 30.0, &Status);
C_SetDataInteger(LineHandle, "NumberOfSegments", 1, 20, &Status);
/* section 2 */
C_SetDataString(LineHandle, "LineType", 2, "LType2", &Status);
C_SetDataDouble(LineHandle, "Length", 2, 50.0, &Status);
C_SetDataInteger(LineHandle, "NumberOfSegments", 2, 10, &Status);
/* section 3 */
C_SetDataString(LineHandle, "LineType", 3, "LType3", &Status);
C_SetDataDouble(LineHandle, "Length", 3, 150.0, &Status);
C_SetDataInteger(LineHandle, "NumberOfSegments", 3, 35, &Status);
```

## Cross-References

- C_SetDataDouble -- referenced but page not yet ingested
- C_SetDataInteger -- referenced but page not yet ingested
- C_SetDataString -- referenced but page not yet ingested
- C_GetDataType -- referenced but page not yet ingested
