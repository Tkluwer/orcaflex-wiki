---
title: "C_SetLibraryPolicy"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SetLibraryPolicy(LPCTSTR lpName, LPCTSTR lpValue, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SetLibraryPolicy.htm"
source_hash: "2fdf2c1856f53e489c89cc01bc977450dc638901.html"
topics: [set, library, policy, licensing, configuration]
related_functions: ["C_DisableModule.md", "C_GetDataType.md"]
---
# C_SetLibraryPolicy

## Signature
```c
void C_SetLibraryPolicy(
    LPCTSTR lpName,
    LPCTSTR lpValue,
    int *lpStatus
);
```

## Description
`C_SetLibraryPolicy` is used to specify module wide policies.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| lpName | LPCTSTR | IN | Points to a null-terminated string containing the policy name. |
| lpValue | LPCTSTR | IN | Points to a null-terminated string containing the policy value. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## Supported Policies

| Name | Value | Comments |
|------|-------|----------|
| `ThickLines` | Minimum thickness of lines drawn in wire frame views, non-negative integer | Although an integer value is required, because the function accepts string values, you must convert the integer to a string, and then pass that string. |
| `JpegCompressionQuality` | An integer value, between 1 and 100 inclusive, that determines the quality of exported JPEG files. | Although an integer value is required, because the function accepts string values, you must convert the integer to a string, and then pass that string. |
| `MinDigitsAfterDecimalSeparator` | Minimum number of digits after the decimal separator, integer between 0 and 3 inclusive | Controls the formatting of floating point values. OrcaFlex attempts to show at least the specified number of digits after the decimal separator. This may not always be achieved if there are too many digits before the decimal separator, or if engineering notation is used. |
| `DisableDynamics` | (not required) | Only search for statics OrcaFlex licences. This is equivalent to calling `C_DisableModule` passing `moduleDynamics`. |
| `RequireDynamics` | (not required) | Only search for full OrcaFlex licences. |
| `FlexNetOnly` | (not required) | Only search for **FlexNet** licences. No search will be made for dongle licences. |
| `DongleOnly` | (not required) | Only search for dongle licences. No search will be made for **FlexNet** licences. |
| `FlexNetFirst` | (not required) | Search for **FlexNet** licences before dongle licences. This policy is ignored if `FlexNetOnly` or `DongleOnly` has been specified. |
| `DongleFirst` | (not required) | Search for dongle licences before **FlexNet** licences. This policy is ignored if `FlexNetOnly` or `DongleOnly` has been specified. |
| `LocalDongle` | (not required) | Only search for licences on a local dongle. This policy is ignored if `FlexNetOnly` has been specified. |
| `NetworkDongle` | (not required) | Only search for licences on a network dongle. This policy is ignored if `FlexNetOnly` has been specified. |
| `EnableBooleanDataType` | (not required) | Enables the `dtBoolean` data type. See `C_GetDataType`. |
| `SuppressProcessorGroupingMapSupport` | (not required) | This policy is only applicable to 64 bit processes on machines with processor groups. By default, when performing calculations with multiple threads, threads will be assigned evenly between all processor groups. This behaviour is suppressed when this policy is active. If group mapping support is suppressed then all threads will run on the same processor group, and will respect the affinity mask of the process. |
| `EnableMultipleOrcFxAPIPythonModuleSupport` | (not required) | This policy is needed for any process that hosts multiple instances of the OrcFxAPI DLL and uses those DLL instances to run embedded Python (external functions, post calculation actions, user defined results, etc.) The policy must be enabled for each OrcFxAPI DLL that is loaded into the process. The canonical example of a process which needs to enable this policy is the Distributed OrcaFlex client. However, it is very rare for a process to host multiple instances of the OrcFxAPI DLL, and so, for the majority of cases, this policy should not be enabled. |

## Notes
> **Notes:**
> - Many of these policies correspond to OrcaFlex command line parameters.
> - The policies relating to licence search must be specified before the first licence search is performed.
> - The `SuppressProcessorGroupingMapSupport` policy must be called before any models are created.

## See Also
- [[C_DisableModule.md]] -- disable specific modules
- [[C_GetDataType.md]] -- query data type (relevant to EnableBooleanDataType)
