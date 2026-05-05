---
title: "General data: User defined results"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Generaldata,Userdefinedresults.htm"
toc_path: "Modelling, data and results|General data"
source_hash: "08ea817207feb0bfbaef13edc000a5dd64deb771.html"
topics: [user-defined-results, python, embedded-python, post-processing, results, frequency-domain, line-results, turbine-results, morison-elements, object-tags, range-jump-suppression, debugging]
entities_referenced: [3DBuoy, 6DBuoy, Line, Turbine, Vessel, FlexJoint, DragChain]
concepts_referenced: [user-defined-results, embedded-python, OrcFxAPI, results-declaration, results-calculation, object-extra-fields, line-result-points, frequency-domain-results, object-tags, range-jump-suppression, numpy, time-history, static-state]
related_pages: ["Generaldata.md", "Generaldata,Results.md"]
last_ingested: "2026-05-05"
---
# General data: User defined results

## Summary
This page is a comprehensive reference for creating user defined results -- custom results defined via Python scripts that extend OrcaFlex's built-in results. It covers the full API: declaration (via `UserDefinedResults()` function returning dicts with `ObjectType`, `Name`, `Units`, `TimeDomainFunction`, and optional fields), calculation (via a function receiving an `info` object with `model`, `modelObject`, `period`, `objectExtra`, etc.), and advanced features including object extra fields, line result points, turbine blade results, Morison element results, frequency domain results, object tags, range jump suppression, and additional `info` attributes (arc length, line type, stiffness values). Six worked examples with downloadable zip files are provided, plus debugging guidance.

## Key Content

User defined results allow you to extend OrcaFlex by defining, using Python scripts, additional results. The data are specified on the general data form.

In essence, user defined results are a convenience feature for post-processing. There is nothing that can be done with user defined results that could not be done with other forms of post-processing. The convenience arises because the user defined results can be used in exactly the same way as any pre-defined results. For example, you can plot graphs of the user defined results in the OrcaFlex GUI. You can extract user defined results using any of the various post-processing interfaces available to OrcaFlex.

> **Note:** See Python Interface: Installation for more information on installing Python, and on the embedded Python distribution that can be automatically installed as part of the OrcaFlex installation process.

## Data

The additional results are defined by one or more user defined results Python objects which specify the following data.

### Source
Specifies whether the script is **embedded** directly in the data, or defined in an **external file**.

### Script (embedded scripts only)
The script.

### Script file name (external files only)
The file name of the script. You can give either its full path or a relative path.

### Parameters (external files only)
Text which is passed to the user defined result function. This text can be used for whatever purposes you like.

## User defined results scripts

Broadly speaking, there are two distinct parts to the user defined results script: the results are (i) declared and (ii) calculated.

### Declaration
In order to declare the result, the Python script must contain a function named `UserDefinedResults`. OrcaFlex will load the Python script that you provide, at the beginning of the statics calculation, call this function whose job it is to declare the names (and other information) of the results, and register these results internally.

Because the declaration function is not called until the beginning of the statics calculation, user defined results are not available on the results form when the model is in reset state.

The `UserDefinedResults` function must return a tuple or list object, with each element being a dict describing one result.

The dict which defines a result must contain, at minimum, the following items:

| Key | Description |
|-----|-------------|
| **ObjectType** | Results are typically only meaningful for specific object types. OrcaFlex will offer this result for each object of the specified type. |
| **Name** | The name of the result. |
| **Units** | The units of the result. This string can contain placeholders which will be substituted for the actual units of the model. For instance **LL** is replaced with **m** (SI) or **ft** (US). Supported placeholders are described in the OrcFxAPI documentation. |
| **TimeDomainFunction** | The function that calculates the time history of the result. |

Further items may also be specified, as illustrated in the more complex examples.

The `UserDefinedResults` function receives a single parameter containing a reference to the model (an instance of the `Model` class).

### Calculation
The calculation function is called when OrcaFlex needs to obtain time history values (or static state results) for the user defined result.

The calculation function is passed a single parameter (by convention named `info`) whose attributes contain additional information required to calculate the time history. The return value must be a numpy array containing the time history values.

As a minimum the info object contains the following attributes:

| Attribute | Description |
|-----------|-------------|
| **model** | A reference to the model, an instance of the `Model` class. Allows querying data and extracting results for any object. |
| **modelObject** | A reference to the object for which results are to be calculated. |
| **modelFileName** | The name of the latest OrcaFlex file (.dat, .yml or .sim). Empty string if not yet saved. |
| **modelDirectory** | The directory containing `modelFileName`. Empty string if not yet saved. |
| **period** | The period for which results are to be calculated, an instance of the `Period` class. Not provided when calculating frequency domain results. |
| **objectExtra** | Additional information relating to the result to be calculated, typically specifying the position on an object at which results are required. |
| **params** | The parameters text defined on the data form for this user defined result object. |

The typical usage pattern is to call `modelObject.TimeHistory()` to extract one or more time histories of pre-defined results, and then to combine them to calculate the user defined result.

> **Note:** The `OrcFxAPI` module is imported implicitly into your user defined results module by the host OrcaFlex process. Therefore, user defined results code can access the implicitly imported `OrcFxAPI` module without explicitly importing it. In some cases it is permitted to explicitly import the `OrcFxAPI` module, and in some cases this is not permitted. Full details are provided in the Python API documentation.

## Examples

### Basic example: Depth for 3D Buoy
```python
import numpy

def Depth(info):
    SeaSurfaceZ = info.modelObject.TimeHistory("Sea surface Z", info.period, info.objectExtra)
    Z = info.modelObject.TimeHistory("Z", info.period, info.objectExtra)
    return SeaSurfaceZ - Z

def UserDefinedResults(model):
    return (
        {
            "ObjectType": OrcFxAPI.ObjectType.Buoy3D,
            "Name": "Depth",
            "Units": "LL",
            "TimeDomainFunction": Depth
        },
    )
```

The simplest possible non-trivial example. Defines a result named "depth" for 3D buoy objects, calculated as sea surface Z minus buoy Z.

### Results requiring object extra fields: Depth for 6D Buoy
Same calculation as above but declared for 6D buoys with `"ObjectExtraFields": [OrcFxAPI.ObjectExtraField.RigidBodyPos]` to enable the user-specified point $\vec{p}$ on the buoy.

### Results for line objects
Line results require the **LineResultPoints** declaration item to specify where results are reported. Possible values:

| Value | Meaning |
|-------|---------|
| `OrcFxAPI.LineResultPoints.Nodes` | Reported at nodes |
| `OrcFxAPI.LineResultPoints.MidSegments` | Reported at mid-segment points |
| `OrcFxAPI.LineResultPoints.MidSegmentsAndEnds` | Reported at mid-segment points and line ends |
| `OrcFxAPI.LineResultPoints.Ends` | Reported at line ends |
| `OrcFxAPI.LineResultPoints.WholeLine` | Reported for the entire line |

Example: Replicating **Pm** (primary membrane stress) as a user defined result using `LineResultPoints.MidSegmentsAndEnds` and setting `info.objectExtra.RadialPos = OrcFxAPI.RadialPos.Mid`.

### Results for turbine objects
Turbine results can be reported for the entire turbine by omitting **ObjectExtraFields**. For blade results, include `OrcFxAPI.ObjectExtraField.BladeIndex`. Blade results support `LineResultPoints` with `Nodes`, `MidSegments`, `MidSegmentsAndEnds`, or `WholeLine`.

### Results for Morison elements
Morison element results for vessels and 6D buoys require `OrcFxAPI.ObjectExtraField.ElementIndex`. Support `LineResultPoints.MidSegments` and `LineResultPoints.WholeLine`.

### Range jump suppression
Range jump suppression is applied to built-in angle results. For user defined results, set `"SuppressRangeJumps": True` in the declaration.

### Using object tags
Object tags allow additional data to be stored in the OrcaFlex model rather than hard-coded in Python scripts. Example: normalising tension by a tag value `Tmax`:

```python
def NormalisedTension(info):
    Te = info.modelObject.TimeHistory("Effective tension", info.period, info.objectExtra)
    Tmax = float(info.lineType.tags.Tmax)
    return Te / Tmax
```

Note that tag values are always strings, so `float()` conversion is needed.

### Additional attributes of the info parameter
For line results, additional `info` attributes are provided:

| Attribute | Available for |
|-----------|---------------|
| `lineType`, `segLength` | Results at segments |
| `lineTypeIn`, `lineTypeOut`, `segLengthIn`, `segLengthOut` | Results at nodes |
| `arclength` | (relative to end A) |
| `sectionArclength` | (relative to first node of section) |
| `stressID`, `stressOD`, `EA`, `EIx`, `EIy`, `GJ` | Results at segments |
| `E` | Segments using homogeneous pipe category |

> **Notes:**
> - The `stressID` and `stressOD` attributes provide the actual numerical values (resolving ~ defaults and variable profiles).
> - The `EA`, `EIx`, `EIy`, `GJ` and `E` attributes provide the **nominal** value when the underlying data is variable.

For turbine blade results: `wingType`, `segLength` (segments); `wingTypeIn`, `wingTypeOut`, `segLengthIn`, `segLengthOut` (nodes); `arclength` (relative to root).

For flex joint and drag chain objects: `flexJointType` and `dragChainType` respectively.

### Frequency domain results
To support frequency domain analysis, add `"FrequencyDomainFunction"` to the declaration. The frequency domain calculation function returns an array of complex-valued results process components instead of a time history. Example:

```python
def NormalisedTensionFD(info):
    Te = info.modelObject.FrequencyDomainResultsProcess("Effective tension", info.objectExtra)
    return Te / getTmax(info.lineType)
```

Even if the result is exclusively used with frequency domain, a time domain function must still be provided for static state results.

## Debugging
- Print to the external code output window: any Python `print` functions are redirected there.
- Declare intermediate-value results during development.
- Use a debugger from an IDE by invoking user defined results code from a small host script.

## Cross-References
- [[Generaldata.md|General data]] (parent form)
- [[Generaldata,Results.md|General data: Results]]
- Python Interface: Introduction, Installation (OrcFxAPI)
- External Functions: ExternalFunctionInfo (units placeholders)
- Model class (Python reference)
- OrcaFlexObject class (Python reference)
- ObjectExtra class (Python reference)
- Period class (Python reference)
- Object tags
- Relative paths
- Line results (result points along the line)
- Turbine results (blade results locations)
- Range jump suppression (Results: time history and XY graphs)
- External code output window (Window menu)
