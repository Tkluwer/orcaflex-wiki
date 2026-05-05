---
title: "C_TranslateDiffractionOutput"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_TranslateDiffractionOutput(TOrcFxAPIHandle DiffractionHandle, int OutputType, int OutputSize, void *lpOutput, const TVector *lpReportingOrigins, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_TranslateDiffractionOutput.htm"
source_hash: "68f753e73eb77a3447fed9dcc42866441ef340aa.html"
topics: [translate, diffraction, output, reporting-origins, orcawave]
related_functions: ["C_GetDiffractionOutput.md"]
---
# C_TranslateDiffractionOutput

## Signature
```c
void C_TranslateDiffractionOutput(
    TOrcFxAPIHandle DiffractionHandle,
    int OutputType,
    int OutputSize,
    void *lpOutput,
    const TVector *lpReportingOrigins,
    int *lpStatus
);
```

## Description
Call `C_TranslateDiffractionOutput` to translate the results of a diffraction calculation to specified reporting origins. After calling this function, the results are expressed with respect to axes through the specified reporting origins and parallel to the body axes.

In order to translate diffraction results, you must first call `C_GetDiffractionOutput` to obtain results, and then subsequently call `C_TranslateDiffractionOutput` to translate these results.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| DiffractionHandle | TOrcFxAPIHandle | IN | The diffraction handle returned by `C_CreateDiffraction`. |
| OutputType | int | IN | Specifies the type of output which is being translated. This must be the same value that was passed to `C_GetDiffractionOutput`. Only the following output types are supported: `dotAddedMass`, `dotInfiniteFrequencyAddedMass`, `dotDamping`, `dotLoadRAOsHaskind`, `dotLoadRAOsDiffraction`, `dotDisplacementRAOs`. |
| OutputSize | int | IN | The size of the output, as returned by the call to `C_GetDiffractionOutput`. |
| lpOutput | void* | IN/OUT | Pointer to the output buffer which was populated by the call to `C_GetDiffractionOutput`. |
| lpReportingOrigins | const TVector* | IN | An array of reporting origins. The length of the array must equal the number of included bodies, $N_b$. Each reporting origin should be given in the body coordinates of the corresponding body. After the translation, the results are with respect to axes through the specified reporting origins and parallel to the body axes. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[C_GetDiffractionOutput.md]] -- obtain diffraction output before translating
