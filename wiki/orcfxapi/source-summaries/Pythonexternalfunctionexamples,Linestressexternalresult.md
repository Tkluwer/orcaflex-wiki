---
title: "Python external function examples: Line stress external result"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonexternalfunctionexamples,Linestressexternalresult.htm"
toc_path: "External functions|Python external functions|Python external function examples"
source_hash: "25117718ac260666a710bf2f2e90987881780a71.html"
topics: ["python-external-functions", "examples", "line-stress", "external-result", "track-calculation", "fatigue", "bend-stiffness", "json"]
entities_referenced: ["ExternalFunctionInfo", "Line"]
concepts_referenced: ["track-calculation", "external-result", "register-results", "log-result", "derive-result", "instantaneous-calculation-data", "fatigue-analysis", "externally-calculated-stress", "json", "theta-symbol"]
related_pages: ["Pythonexternalfunctions.md", "Pythonexternalfunctions,InstantaneousCalculationData.md", "Pythonexternalfunctionexamples,Introduction.md", "Nativeexternalfunctionexamples,Linestressexternalresult.md"]
last_ingested: "2026-05-05"
---
# Python external function examples: Line stress external result

## Summary
This page documents a Python external function example that provides a custom line stress result using the track calculation feature of the bend stiffness variable data source. The external function, specified as a tracking function, gets access to line node instantaneous calculation data without implementing bend stiffness itself. It registers a single "External Stress" result, logs curvature and wall tension at each half segment during simulation, and derives stress values using user-specified JSON parameters (wall tension factor, curvature factor, theta). The result can be consumed by OrcaFlex fatigue analysis, with the `%theta%` symbol enabling automated multi-angle extraction.

## Key Content

### Overview
This example uses the track calculation feature of the OrcaFlex bend stiffness variable data source to provide a custom line stress result. The track calculation feature allows an external function access to line node instantaneous calculation data without incurring the performance expense of having to calculate bend stiffness within the external function. The external function is specified as a tracking function in the **bending stiffness** data source on the variable data form.

This example comprises OrcaFlex file `LineStressExternalResult.dat`, Python script `LineStressExternalResult.py` and fatigue file `ExternallyCalculatedStress.ftg`.

The custom stress result calculated by this example allows the user to specify tension and curvature stress factors as well as the component angle. To do this the function needs to log the curvature values and wall tension for each half segment. The curvature values are available from the `info.InstantaneousCalculationData` object provided by OrcaFlex to the `TrackCalculation` method. In this example the line has fifty segments of one line type which results in one hundred instances of the external function being created. There is one instance for each half segment.

### Code details
Our single custom result is registered when the method `RegisterResults` is called, specifying the result name, *External Stress*, and the result units to appear on the OrcaFlex results selection form. Registration also supplies a numerical ID which OrcaFlex uses to refer to this result. Although this method will be called once for each instance, OrcaFlex only permits unique result IDs and ignores subsequent registrations. Following the call to `RegisterResults`, each instance's `Initialise` method is called. During `Initialise` a working data object (an instance of `NodeHalfSegmentData`) is created. We can't set the arc length in the `Initialise` method as this data is not provided until the call to `TrackCalculation`.

The `TrackCalculation` method is called once per log interval, before the call to `LogResult`. This method is passed the instantaneous data for the half segment in the `info.InstantaneousCalculationData` property. From this we can set the arc length and curvature values in our working data. In the following call to `LogResult` we query the model to obtain the wall tension at the half segment arc length. This data is logged with OrcaFlex by setting the `info.LogData` property and using the Python `json` module to convert the array of tension and curvature to a string.

When requesting this result from OrcaFlex, the user can specify stress factors for tension and curvature, and an angular position. These parameters are passed to the `DeriveResult` method in the `info.ObjectExtra.ExternalResultText` property. The parameter text needs to be in JSON format for this example. A tension and stress factor of 1.1 and 1.2 respectively with a theta of 45.0 degrees would be represented in the external result text as:

```json
{"w": 1.1, "c": 1.2, "t": 45.0}
```

The `DeriveResult` method retrieves the saved log data for the current sample period from the `info.LogData` property and converts this back into Python values using the `json` module. Next the external result text is also parsed using `json`. Finally the stress result is calculated and returned to OrcaFlex by setting the `info.Value` property.

### Using external stress for fatigue analysis
An externally calculated result variable can be consumed by the OrcaFlex fatigue module. This allows you to define a bespoke stress result in your Python code and let OrcaFlex calculate and collate fatigue damage.

An example of this can be found in the fatigue file `ExternallyCalculatedStress.ftg`. Note that the *damage calculation* data is set to *externally calculated stress*. The *stress result* data item is *External Stress* and the *component name* data item is used to specify the external result text:

```json
{"w": 10, "c": 250e3, "t": %theta%}
```

Note that we use the special symbol `%theta%` rather than specifying a fixed value. The reason being that we extract multiple stress results, at different circumferential points, at each arc length along the line. When OrcaFlex calls the external function it replaces `%theta%` with the true theta value, in degrees, and then calls `DeriveResult`.

One final point to make is that fatigue analysis is one of the most demanding calculations that OrcaFlex performs. Using externally calculated stress can lead to rather slow performance of the fatigue calculation. This is one scenario where the performance benefits of a native external function (see the C++ External Function Examples) could out-weigh the convenience of Python.

## Cross-References
- [[Pythonexternalfunctions.md|Python External Functions]] -- main documentation
- [[Pythonexternalfunctions,InstantaneousCalculationData.md|Instantaneous Calculation Data]]
- [[Pythonexternalfunctionexamples,Introduction.md|Python External Function Examples: Introduction]]
- [[Nativeexternalfunctionexamples,Linestressexternalresult.md|Native Line Stress External Result]]
