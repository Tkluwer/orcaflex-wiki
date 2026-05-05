---
title: "C_GetFatigueOutput"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetFatigueOutput(TOrcFxAPIHandle FatigueHandle, int OutputType, int *lpOutputSize, void *lpOutput, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetFatigueOutput.htm"
source_hash: "f69074a3b61621519735306ae864ac309f38ddb0.html"
topics: [c-api, fatigue, output, results]
related_functions: ["C_CreateFatigue.md"]
---
# C_GetFatigueOutput

## Signature
```c
void C_GetFatigueOutput(
    TOrcFxAPIHandle FatigueHandle,
    int OutputType,
    int *lpOutputSize,
    void *lpOutput,
    int *lpStatus
);
```

## Description
Call `C_GetFatigueOutput` to obtain the results of a fatigue analysis.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| FatigueHandle | TOrcFxAPIHandle | IN | The fatigue analysis handle returned by `C_CreateFatigue`. |
| OutputType | int | IN | Specifies which type of output is obtained. See the output format table below for available output types. |
| lpOutputSize | int* | IN/OUT | Points to a variable containing the output buffer size. On input this must be set to the size of output buffer provided by the caller in `lpOutput`. On output the function sets this variable to the required size of the output buffer. If the results are not available, the output size is set to 0. |
| lpOutput | void* | OUT | Pointer to the output buffer, which is allocated by the caller. To determine the required size, make two calls: first with `lpOutput = NULL` to get the required size, then with a properly allocated buffer. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Results are returned via `lpOutput`, and status via `lpStatus`. |

## Output Format

The output is a multidimensional array, in row-major order.

| Output type | Base type | Dimensions | Description / notes |
|-------------|-----------|------------|---------------------|
| `fotOutputPointCount` | `int` | 1 | The number of output points, $N_o$. |
| `fotHomogeneousPipeOutputPointDetails` | `TFatigueHomogeneousPipeOutputPointDetails` | $N_o$ | Details for each line output point of a homogeneous pipe damage calculation. Superseded by `fotHomogeneousPipeOutputPointDetails2`. |
| `fotHomogeneousPipeOutputPointDetails2` | `TFatigueHomogeneousPipeOutputPointDetails2` | $N_o$ | Details for each line output point of a homogeneous pipe damage calculation. |
| `fotComponentOutputPointDetails` | `TFatigueComponentOutputPointDetails` | $N_o$ | Details for each line output point of a stress factor damage calculation or an externally calculated stress damage calculation. |
| `fotMooringOutputPointDetails` | `TFatigueMooringOutputPointDetails` | $N_o$ | Details for each line output point of a mooring damage calculation. |
| `fotShear7OutputPointDetails` | `TFatigueShear7OutputPointDetails` | $N_o$ | Details for each line output point of a Shear7 damage calculation. |
| `fotHistogramOutputPointDetails` | `THistogramOutputPointDetails` | $N_o$ | Details for each line output point of a histogram calculation. Superseded by `fotHistogramOutputPointDetails2`. |
| `fotHistogramOutputPointDetails2` | `THistogramOutputPointDetails2` | $N_o$ | Details for each line output point of a histogram calculation. |
| `fotTheta` | `double` | $N_t$ | The circumferential positions, in degrees, at which results are reported. $N_t$ can be obtained using the `"ThetaCount"` data name. If the analysis is not performed at circumferential positions then $N_t$ is 0. |
| `fotDeterministicLoadCaseDamage` | `TFatigueDeterministicLoadCaseDamage` | $N_l$, $N_o$, $N_c$, $N_t$ | Fatigue damage results for each load case, output point, component and theta. Available for deterministic analysis types (regular and rainflow). $N_l$ = load case count, $N_c$ = component count. Dimensions omitted if not applicable. |
| `fotSpectralLoadCaseDamage` | `TFatigueSpectralLoadCaseDamage` | $N_l$, $N_o$, $N_c$, $N_t$ | Fatigue damage results for spectral analysis types. Dimensions handled same as `fotDeterministicLoadCaseDamage`. |
| `fotShear7LoadCaseDamage` | `TFatigueShear7LoadCaseDamage` | $N_l$, $N_o$ | Fatigue damage results for each load case and output point. Available for Shear7 analysis. |
| `fotOverallDamage` | `TFatigueOverallDamage` | $N_o$, $N_c$, $N_t$ | Overall (summed over all load cases) fatigue damage results. Dimensions omitted if not applicable. |
| `fotHistogramBins` | `double` | $N_b$ | The upper end point of the histogram bins. $N_b$ is the number of bins. |
| `fotHistogramLoadCaseCycleRate` | `double` | $N_l$, $N_o$, $N_t$, $N_b$ | The cycle rates, in cycles per second, for each load case, output point and theta. Dimensions omitted if not applicable. |
| `fotHistogramCombinedCycleRate` | `double` | $N_o$, $N_t$, $N_b$ | The combined (summed over all load cases) cycle rates, in cycles per second. Dimensions omitted if not applicable. |

## Notes

### Dimensions
Unless an alternative method is documented above, the dimensions should be inferred from the required array size.

### Struct base types
Output types that are arrays of struct require special consideration because these structs may be extended in future releases. You must find the array length ($N$) as documented and the required array size ($S$). The struct size can then be determined as $S / N$. For example:

```c
int No;
int OutputSize = sizeof(No);
int Status;
C_GetFatigueOutput(FatigueHandle, fotOutputPointCount, &OutputSize, &No, &Status);
OutputSize = 0;
C_GetFatigueOutput(FatigueHandle, foTFatigueHomogeneousPipeOutputPointDetails, &OutputSize, NULL, &Status);
int StructSize = OutputSize / No;
if (StructSize < sizeof(TFatigueHomogeneousPipeOutputPointDetails))
    // incompatible version, handle error

unsigned char *lpOutput = new unsigned char[OutputSize];
C_GetFatigueOutput(FatigueHandle, foTFatigueHomogeneousPipeOutputPointDetails, &OutputSize, lpOutput, &Status);
for (int i = 0; i < No; i++) {
    TFatigueHomogeneousPipeOutputPointDetails* lpItem = static_cast<TFatigueHomogeneousPipeOutputPointDetails*>(lpOutput[i * StructSize]);
    // use *lpItem
}
delete[] lpOutput;
```

## See Also
- [[C_CreateFatigue.md]] -- creates a fatigue analysis handle
