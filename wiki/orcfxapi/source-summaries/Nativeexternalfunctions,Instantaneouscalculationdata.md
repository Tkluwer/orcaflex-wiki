---
title: "Native external functions: Instantaneous calculation data"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Nativeexternalfunctions,Instantaneouscalculationdata.htm"
toc_path: "External functions|Native external functions"
source_hash: "8a70cb4eb8e8a1b2a3863700e97bfea62fd1048b.html"
topics: ["native-external-functions", "instantaneous-calculation-data", "data-structures"]
entities_referenced: ["TExtFnInfo", "TBuoyInstantaneousCalculationData", "TVesselInstantaneousCalculationData", "TWingInstantaneousCalculationData", "TNodeInstantaneousCalculationData", "TConstraintInstantaneousCalculationData", "TTurbineInstantaneousCalculationData"]
concepts_referenced: ["instantaneous-calculation-data", "external-function-data-access"]
related_pages: ["Nativeexternalfunctions.md", "Externallycalculatedaxialstiffness.md", "Externallycalculatedbendstiffness.md", "Externallycalculatedtorsionalstiffness.md"]
last_ingested: "2026-05-05"
---
# Native external functions: Instantaneous calculation data

## Summary
This page documents the `lpInstantaneousCalculationData` member of `TExtFnInfo`, which provides external functions with information about an OrcaFlex object's instantaneous state (position, orientation, velocity, etc.). The page maps each OrcaFlex object type to its corresponding instantaneous calculation data structure: 6D buoys use `TBuoyInstantaneousCalculationData`, vessels use `TVesselInstantaneousCalculationData`, wings use `TWingInstantaneousCalculationData`, lines use `TNodeInstantaneousCalculationData`, constraints use `TConstraintInstantaneousCalculationData`, and turbines use `TTurbineInstantaneousCalculationData`.

## Key Content

### Overview
Some external functions provide information about the OrcaFlex object's instantaneous state (e.g. position, orientation, velocity etc.) through `lpExtFnInfo->lpInstantaneousCalculationData`.

Some external functions do not provide any such information and set this member to `NULL`. For those that do provide information, it differs for each type of OrcaFlex object as described below:

### 6D Buoys
For external functions for 6D buoys `lpInstantaneousCalculationData` points to a `TBuoyInstantaneousCalculationData` structure.

### Vessels
For external functions for vessels `lpInstantaneousCalculationData` points to a `TVesselInstantaneousCalculationData` structure.

### Wings
For external functions for wings `lpInstantaneousCalculationData` points to a `TWingInstantaneousCalculationData` structure.

### Lines
For external functions for lines `lpInstantaneousCalculationData` points to a `TNodeInstantaneousCalculationData` structure.

### Constraints
For external functions for constraints `lpInstantaneousCalculationData` points to a `TConstraintInstantaneousCalculationData` structure.

### Turbines
For external functions for turbines `lpInstantaneousCalculationData` points to a `TTurbineInstantaneousCalculationData` structure.

## Cross-References
- [[Nativeexternalfunctions.md|Native External Functions]] -- main documentation
- [[Externallycalculatedaxialstiffness.md|Externally Calculated Axial Stiffness]]
- [[Externallycalculatedbendstiffness.md|Externally Calculated Bend Stiffness]]
- [[Externallycalculatedtorsionalstiffness.md|Externally Calculated Torsional Stiffness]]
- `TExtFnInfo` struct (not yet ingested)
- `TBuoyInstantaneousCalculationData` struct (not yet ingested)
- `TConstraintInstantaneousCalculationData` struct (not yet ingested)
- `TNodeInstantaneousCalculationData` struct (not yet ingested)
- `TTurbineInstantaneousCalculationData` struct (not yet ingested)
- `TVesselInstantaneousCalculationData` struct (not yet ingested)
- `TWingInstantaneousCalculationData` struct (not yet ingested)
