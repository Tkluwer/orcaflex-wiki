---
title: "Python external function examples: Current functions used elsewhere"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonexternalfunctionexamples,Currentfunctionsusedelsewhere.htm"
toc_path: "External functions|Python external functions|Python external function examples"
source_hash: "5ea7d51c44753da86cdebc32820b9a84b17ac089.html"
topics: ["python-external-functions", "examples", "current-functions", "reuse", "applied-loads", "winch"]
entities_referenced: ["Line", "Winch"]
concepts_referenced: ["external-function-reuse", "variable-data-source", "applied-load", "winch-payout-rate", "data-name-check"]
related_pages: ["Pythonexternalfunctions.md", "Pythonexternalfunctionexamples,Currentfunctions.md", "Pythonexternalfunctionexamples,Introduction.md"]
last_ingested: "2026-05-05"
---
# Python external function examples: Current functions used elsewhere

## Summary
This page demonstrates that Python external function classes written for one purpose (calculating current) can be reused for entirely different OrcaFlex variable data items (line applied loads and winch payout rates). The same `CurrentFunctionExamples.py` script from the Current functions example is used unchanged. The page also notes that `info.DataName` checks will cause the `MovingAverageSpeedAndDirection` class to fail when used outside its intended context, and discusses observations from the workspace files about winch velocity and line dynamic offset results.

## Key Content

### Overview
The example classes that provide current speed in our previous example can also be used for other OrcaFlex variable data. In the provided data file we link the output values from these classes to a line applied load and to winch behaviour.

This example comprises OrcaFlex data file `CurrentExamplesUsedElsewhere.dat` and workspace files `CurrentExamplesUsedElsewhere_lines.wrk` and `CurrentExamplesUsedElsewhere_winches.wrk`. The Python script is unchanged from the Current functions topic.

We do not make use of the final class `MovingAverageSpeedAndDirection`, because the methods there check for the expected current data names. If this class was used for a line applied load, or a winch payout rate, as in this file, those checks on `info.DataName` would fail, as should be expected.

Renaming of variables etc. within the code to match the script to the language of the domain would be strongly recommended. However, this example demonstrates that it is not essential to do so. We hope that this emphasises the freedom that you can have with external functions -- they can implement general mathematical models, and then you can use those across the range of available entry points that OrcaFlex provides.

### Workspace notes
The workspace for our demonstration winches presents winch velocity, and also includes a plot of the wind speed. Winch velocity shows directly the output from the external functions, because they are used to control payout rate on the winch data form. The close relationship between wind speed and wind-proportional winch 2 is clear. Winch 3 uses the moving average variable data, and you can observe both the smoothing effect and the time lag that a moving average value creates relative to the source history.

The workspace presenting line results shows dynamic x offset of each mid point for the lines in the model. There is an applied load at the middle node of each line, using one of the three different external functions. The wind speed is also shown, so that the relationship with the offsets can be noted.

Our output from OrcaFlex from lines is further removed from the external function outputs, because lines do not provide applied load results at their nodes.

Because we show dynamic x results, we should begin by understanding the static state. The line with load from increasing speed has zero load and zero offset in statics. The variable data source initial value is zero, and this is not changed in the class `Initialise` method. The line with wind-proportional load has an initial value of 1.7 on the OrcaFlex variable data form, and again this is not changed in the class `Initialise` method. Finally the line with moving average load has an initial value of 1.7 on the OrcaFlex variable data form, but this is changed to 0.45 in the class `Initialise` method. These three different values explain the initial static offsets of the line catenaries along the global X direction.

## Cross-References
- [[Pythonexternalfunctions.md|Python External Functions]] -- main documentation
- [[Pythonexternalfunctionexamples,Currentfunctions.md|Current Functions Example]]
- [[Pythonexternalfunctionexamples,Introduction.md|Python External Function Examples: Introduction]]
