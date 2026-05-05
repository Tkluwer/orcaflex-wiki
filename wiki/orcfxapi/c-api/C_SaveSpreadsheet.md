---
title: "C_SaveSpreadsheet"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SaveSpreadsheet(TOrcFxAPIHandle ObjectHandle, int SpreadsheetType, void *lpParameters, LPCTSTR lpFileName, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SaveSpreadsheet.htm"
source_hash: "48770bf323bab08c673912c7c3dfaf229758d4a5.html"
topics: [save, spreadsheet, results, file-output, excel, csv]
related_functions: ["C_SaveSpreadsheetMem.md", "TLineClashingReportParameters.md", "TAirGapReportParameters.md"]
---
# C_SaveSpreadsheet

## Signature
```c
void C_SaveSpreadsheet(
    TOrcFxAPIHandle ObjectHandle,
    int SpreadsheetType,
    void *lpParameters,
    LPCTSTR lpFileName,
    int *lpStatus
);
```

## Description
Call `C_SaveSpreadsheet` to save a spreadsheet containing one of the supported output types as specified by the `SpreadsheetType` parameter.

**Unicode/ANSI**: The Unicode function name is `C_SaveSpreadsheetW` and the ANSI function name is `C_SaveSpreadsheetA`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object. For `sptWaveSearch`, `sptLineTypesPropertiesReport`, `sptCodeChecksReport`, `sptReferencesReport`: model handle. For `sptConnectionsReport`: object or model handle. For `sptDiffractionResults`, `sptDiffractionMeshDetails`, `sptDiffractionWaveComponents`: diffraction handle. For `sptAddedMassDampingData`: vessel type or multibody group handle. Otherwise: handle of the object for which output is desired. |
| SpreadsheetType | int | IN | Identifies the type of spreadsheet to save: `sptSummaryResults`, `sptFullResults`, `sptWaveSearch`, `sptVesselDisplacementRAOs`, `sptVesselSpectralResponse`, `sptLineClashingReport`, `sptDetailedProperties`, `sptLineTypesPropertiesReport`, `sptCodeChecksReport`, `sptSupportGeometryTable`, `sptAirGapReport`, `sptDiffractionResults`, `sptDiffractionMeshDetails`, `sptDiffractionWaveComponents`, `sptAddedMassDampingData`, `sptConnectionsReport`, `sptReferencesReport`. |
| lpParameters | void* | IN | A pointer to a `TLineClashingReportParameters` structure if `sptLineClashingReport`; a pointer to a `TAirGapReportParameters` structure if `sptAirGapReport`; `NULL` otherwise. |
| lpFileName | LPCTSTR | IN | Points to a null-terminated string containing the name of the file to be saved. The file can be an Excel spreadsheet (`.xlsx` or `.xls`), a tab delimited file (`.txt`) or a comma separated file (`.csv`). The decision is taken based on the file extension that you specify. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[C_SaveSpreadsheetMem.md]] -- save spreadsheet to memory
- [[TLineClashingReportParameters.md]] -- parameters for line clashing report
- [[TAirGapReportParameters.md]] -- parameters for air gap report
