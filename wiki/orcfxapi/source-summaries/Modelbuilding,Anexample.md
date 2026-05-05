---
title: "Model building: An example"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Modelbuilding,Anexample.htm"
toc_path: "Model building"
source_hash: "11b12e63afa79c9575407c699d8d9798da9e75b7.html"
topics: ["model-building", "example", "c-program", "tutorial"]
entities_referenced: ["C_CreateModel", "C_ClearModel", "C_CreateObject", "C_SetDataDouble", "C_SetDataInteger", "C_SetDataString", "C_ObjectCalled", "C_SaveData", "C_DestroyModel", "C_GetLastErrorString"]
concepts_referenced: ["model-building", "error-handling", "wave-train-setup", "line-setup", "vessel-setup", "object-connection"]
related_pages: ["Modelbuilding,Introduction.md", "Modelbuilding,Creatingobjects.md", "Modelbuilding,Settingthedata.md", "Modelbuilding,Morecomplexdata.md"]
last_ingested: "2026-05-05"
---
# Model building: An example

## Summary
This page presents a complete C program that demonstrates model building with the OrcFxAPI. The example creates a model with a Vessel Type, a Vessel, and a Line with two sections, connects the line end A to the vessel and anchors end B, sets up two JONSWAP wave trains, saves the model to a data file, and then destroys it. It also includes a `CheckStatus` helper function for robust error handling.

## Key Content

The example C program below illustrates the techniques described in the previous topics.

[Download this example as a text file.](https://www.orcina.com/webhelp/OrcFxAPI/Content/html/c_example.txt)

```c
#include <stdio.h>
#include <stdlib.h>
#include "OrcFxAPI.h"

#define VesselName "The vessel"
#define DraughtName "The draught"

void CheckStatus(int Status)
{
    if (Status!=stOK) {
        int Length = C_GetLastErrorString(NULL);
        LPSTR ErrorString = malloc((size_t) Length);
        C_GetLastErrorString(ErrorString);
        printf("Error: %s\n", ErrorString);
        free(ErrorString);
        exit(0);
    }
}

void SetWaveTrainData(TOrcFxAPIHandle EnvironmentHandle, LPCSTR WaveTrainName, double Hs, double Direction)
{
    int Status;

    /* select this wavetrain */
    C_SetDataString(EnvironmentHandle, "SelectedWaveTrain", 0, WaveTrainName, &Status);
    CheckStatus(Status);
  
    /* set the data */
    C_SetDataString(EnvironmentHandle, "WaveTrainType", 0, "JONSWAP", &Status);
    CheckStatus(Status);
  
    C_SetDataDouble(EnvironmentHandle, "WaveTrainHs", 0, Hs, &Status);
    CheckStatus(Status);
  
    C_SetDataDouble(EnvironmentHandle, "WaveTrainDirection", 0, Direction, &Status);
    CheckStatus(Status);
}

int main(int argc, char **argv)
{
    if (argc!=2) {
        printf("Error: must pass the data file name as the single command line parameter\n");
    } else {
        int Status;
        TOrcFxAPIHandle ModelHandle, EnvironmentHandle, VesselTypeHandle, VesselHandle, LineHandle;
        TObjectInfo ObjectInfo;
    
        /* create the model */
        C_CreateModel(&ModelHandle, 0, &Status);
        CheckStatus(Status);
        
        /* this is not strictly necessary since we have just created the model */
        C_ClearModel(ModelHandle, &Status);
        CheckStatus(Status);
        
        /* create a Vessel Type */
        C_CreateObject(ModelHandle, otVesselType, &VesselTypeHandle, &Status);
        CheckStatus(Status);
        
        /* create a Vessel (it will use the Vessel Type just created) */
        C_CreateObject(ModelHandle, otVessel, &VesselHandle, &Status);
        CheckStatus(Status);
        
        C_SetDataString(VesselHandle, "Name", 0, VesselName, &Status);
        CheckStatus(Status);
        
        /* create a Line (a Line Type will be created automatically since none yet exist) */
        C_CreateObject(ModelHandle, otLine, &LineHandle, &Status);
        CheckStatus(Status);
        
        /* connect the Line top end to the Vessel */
        C_SetDataString(LineHandle, "EndAConnection", 0, VesselName, &Status);
        CheckStatus(Status);
        
        /* anchor the Line bottom end */
        C_SetDataString(LineHandle, "EndBConnection", 0, "Anchored", &Status);
        CheckStatus(Status);
        
        /* set the Line end positions */
        C_SetDataDouble(LineHandle, "EndAX", 0, 50.0, &Status);
        CheckStatus(Status);
        
        C_SetDataDouble(LineHandle, "EndAY", 0, 0.0, &Status);
        CheckStatus(Status);
        
        C_SetDataDouble(LineHandle, "EndAZ", 0, 10.0, &Status);
        CheckStatus(Status);
        
        C_SetDataDouble(LineHandle, "EndBX", 0, 220.0, &Status);
        CheckStatus(Status);
        
        C_SetDataDouble(LineHandle, "EndBY", 0, 0.0, &Status);
        CheckStatus(Status);
        
        C_SetDataDouble(LineHandle, "EndBZ", 0, 0.0, &Status);
        CheckStatus(Status);
        
        /* give the line 2 sections */
        C_SetDataInteger(LineHandle, "NumberOfSections", 0, 2, &Status);
        CheckStatus(Status);
        
        /* set the section lengths and segmentation */
        /* first of all section 1 ... */
        C_SetDataDouble(LineHandle, "Length", 1, 90.0, &Status);
        CheckStatus(Status);
        
        C_SetDataDouble(LineHandle, "TargetSegmentLength", 1, 5.0 , &Status);
        CheckStatus(Status);
        
        /* ... and then section 2 */
        C_SetDataDouble(LineHandle, "Length", 2, 130.0, &Status);
        CheckStatus(Status);
        
        C_SetDataDouble(LineHandle, "TargetSegmentLength", 2, 9.0, &Status);
        CheckStatus(Status);
        
        /* setup wave train data */
        C_ObjectCalled(ModelHandle, "Environment", &ObjectInfo, &Status);
        CheckStatus(Status);
        
        EnvironmentHandle = ObjectInfo.ObjectHandle;
        C_SetDataInteger(EnvironmentHandle, "NumberOfWaveTrains", 0, 2, &Status);
        CheckStatus(Status);
        
        SetWaveTrainData(EnvironmentHandle, "Wave1", 4.0, 120.0);
        SetWaveTrainData(EnvironmentHandle, "Wave2", 3.7, 67.0);
        
        /* save the model */
        C_SaveData(ModelHandle, argv[1], &Status);
        CheckStatus(Status);
        
        /* destroy the model */
        C_DestroyModel(ModelHandle, &Status);
        CheckStatus(Status);
    }

    return 0;
}
```

## Cross-References

- C_CreateModel -- referenced but page not yet ingested
- C_ClearModel -- referenced but page not yet ingested
- C_CreateObject -- referenced but page not yet ingested
- C_SetDataDouble -- referenced but page not yet ingested
- C_SetDataInteger -- referenced but page not yet ingested
- C_SetDataString -- referenced but page not yet ingested
- C_ObjectCalled -- referenced but page not yet ingested
- C_SaveData -- referenced but page not yet ingested
- C_DestroyModel -- referenced but page not yet ingested
- C_GetLastErrorString -- referenced but page not yet ingested
- TOrcFxAPIHandle -- referenced but page not yet ingested
- TObjectInfo -- referenced but page not yet ingested
- Download link: c_example.txt (external text file)
