---
title: "MATLAB reference: ofx"
product: "OrcFxAPI"
type: reference
language: "MATLAB"
signature: "ofx (static class)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/MATLABreference,ofx.htm"
source_hash: "f8981783c4211c70ea45269610e24795f5fc36fd.html"
topics: [matlab, static-class, utility, general]
related_functions: ["ofxModel.md", "ofxObject.md", "ofxExtremeStatistics.md"]
---
# MATLAB reference: ofx

## Description
The ofx class is a static class to encapsulate general functions and constants for the OrcaFlex API.

## Functions

### DLLVersion
```matlab
ofx.DLLVersion
```
Returns the version number of OrcaFlex DLL being used, as a string. Calls `C_GetDLLVersion`.

### DLLLocation
```matlab
ofx.DLLLocation
```
Returns the path of the OrcaFlex DLL being used.

### SetLibraryPolicy
```matlab
ofx.SetLibraryPolicy(name[, value])
```
Specifies module wide policies as listed in the C API function `C_SetLibraryPolicy`.

### FileCreatorVersion
```matlab
ofx.FileCreatorVersion(filename)
```
Returns the version of OrcaFlex used to create the OrcaFlex data or simulation file identified by `filename`. Calls `C_GetFileCreatorVersion`.

### BinaryFileType
```matlab
ofx.BinaryFileType(filename)
```
Returns the OrcaFlex file type of the file `filename`. The value returned is one of: `ofx.ftDataFile`, `ofx.ftStaticStateSimulationFile`, `ofx.ftDynamicSimulationFile`. Calls `C_GetBinaryFileType`.

### RestartParentFileName
```matlab
ofx.RestartParentFileName(filename)
```
Returns the parent file name for the specified restart analysis file. If the specified file is not a restart file then `[]` is returned.

### CreateModelParams
```matlab
ofx.CreateModelParams(threadCount)
```
Returns a `CreateModelParams` structure with the `ThreadCount` field set to `threadCount`. Represents the C API structure `TCreateModelParams` and is used when creating a model.

### Period
```matlab
ofx.Period
ofx.Period(n)
ofx.Period(from, to)
```
Returns a period structure that represents the C API structure `TPeriod`. With no parameters, the period returned is the whole simulation. With parameter `n`, this must be either an OrcaFlex constant (`ofx.pnBuildUp`, `ofx.pnLatestWave`, `ofx.pnStaticState`) or a stage number. With `from` and `to` times, a specified period is returned.

### OrcaFlex special values
```matlab
ofx.OrcinaDefaultReal
ofx.OrcinaDittoReal
ofx.OrcinaInfinity
ofx.OrcinaUndefinedReal
ofx.OrcinaNullReal
ofx.OrcinaDefaultWord
```
Return `double` values representing special data values in OrcaFlex. See the C API documentation for `OrcinaDefaultReal`, `OrcinaDittoReal`, `OrcinaInfinity`, `OrcinaUndefinedReal`, `OrcinaNullReal`, and `OrcinaDefaultWord`.

### MoveObjectPoint
```matlab
ofx.MoveObjectPoint(object, pointIndex)
```
Returns a structure with the same fields as `TMoveObjectPoint`. The `object` parameter is an `ofxObject` and `pointIndex` is as described in `TMoveObjectPoint`.

### MoveObjectSpecification
```matlab
ofx.MoveObjectDisplacementSpecification(displacement)
ofx.MoveObjectPolarDisplacementSpecification(direction, distance)
ofx.MoveObjectNewPositionSpecification(referenceObject, referencePointIndex, newPosition)
ofx.MoveObjectHorizontalRotationSpecification(angle, centre)
ofx.MoveObjectGeneralRotationSpecification(angle, centre, axisAzimuth, axisDeclination)
```
Creates a `MoveObjectSpecification` structure containing the same fields as `TMoveObjectSpecification`.

### MoveObjects
```matlab
ofx.MoveObjects(specification, points)
```
Exposes the functionality of the OrcaFlex move selected objects wizard. The `specification` parameter is a `MoveObjectSpecification` structure. The `points` parameter is a cell array of `MoveObjectPoint` structures. Calls `C_MoveObjects`.

### CompoundProperties
```matlab
CompoundProperties(objects[, referenceObject][, referencePoint])
```
Returns overall properties for a collection of objects, specified by `objects` cell array. Returns a structure with fields corresponding to `TCompoundProperties`. Properties are reported with respect to the axes of the `referenceObject` and `referencePoint`.

### ExchangeObjects
```matlab
ofx.ExchangeObjects(object1, object2)
```
Changes the order in which objects appear in their containing list by exchanging them. Calls `C_ExchangeObjects`.

### CalculateMooringStiffness
```matlab
ofx.CalculateMooringStiffness(vessels)
```
Calculates the mooring stiffness for the specified vessels. The `vessels` parameter must be a cell array containing one or more vessel objects. The stiffness is returned in a $6N \times 6N$ array, where $N$ is the number of vessels.

### ReadPanelMesh
```matlab
result = ofx.ReadPanelMesh(filename, format[, scale][, bodyNumber][, importDryPanels])
```
Imports the panel mesh file named `filename`. The **format** parameter can be one of: `ofx.mfWamitGdf`, `ofx.mfWamitFdf`, `ofx.mfWamitCsf`, `ofx.mfNemohDat`, `ofx.mfHydrostarHst`, `ofx.mfAqwaDat`, `ofx.mfSesamFem`, `ofx.mfGmshMsh`, `ofx.mfWavefrontObj`. The return value is a structure with fields `panels` (array of panel vertices) and `symmetry` (one of `ofx.msNone`, `ofx.msXZ`, `ofx.msYZ`, or `ofx.msXZYZ`).

### SaveWamitGdfPanelMesh
```matlab
ofx.SaveWamitGdfPanelMesh(filename, panels, header, ulen, grav, isX, isY)
```
Saves a panel mesh as a WAMIT GDF file.

### SaveWamitGdfPanelMeshMem
```matlab
result = ofx.SaveWamitGdfPanelMeshMem(panels, header, ulen, grav, isX, isY)
```
Saves a panel mesh as a WAMIT GDF file, returning it as an array of bytes.

### TimeHistorySpecification
```matlab
TimeHistorySpecification(modelObject, varName[, objectExtra])
```
Returns a structure that describes a single time history variable. Used to create structure arrays to pass to `GetMultipleTimeHistories`.

### GetMultipleTimeHistories
```matlab
GetMultipleTimeHistories(specification[, period])
```
Returns time histories for the specified results variables. The columns of the returned array correspond to the time axis, and each specified variable is a row in the array.

### GetMultipleTimeHistoriesCollated
```matlab
GetMultipleTimeHistoriesCollated(specification[, period][, restartModels])
```
Returns time histories for the specified results variables, collated for the specified restart models.

### PanelPressureParameters
```matlab
ofx.PanelPressureParameters(IncludeHydrostaticPressure, IncludeDiffractionPressure, IncludeRadiationPressure)
```
Returns a `panelPressureParameters` structure that represents `TPanelPressureParameters`. With no parameters, all pressure components are included.

### Vector
```matlab
ofx.Vector
ofx.Vector(x, y, z)
ofx.Vector(array)
```
Returns a structure with fields X, Y, Z that represents `TVector`.

### Object extra functions
```matlab
ofx.oeEnvironment(args)
ofx.oeVessel(args)
ofx.oeBuoy(args)
ofx.oeConstraint(args)

ofx.oeEndA
ofx.oeEndB
ofx.oeTouchdown
ofx.oeNodeNum(NodeNum)
ofx.oeArcLength(ArcLength)

ofx.oeWing(WingName)
ofx.oeWinch(WinchConnectionPoint)

ofx.oeSupport(SupportIndex[, SupportedLineName])

ofx.oeTurbine(BladeIndex[, ArcLength])
ofx.oeTurbineEndA(BladeIndex)
ofx.oeTurbineEndB(BladeIndex)

ofx.oeMorisonElement(ElementIndex, ArcLength)

ofx.oeAirGap(RigidBodyPos, SeaSurfaceScalingFactor)

ofx.ObjectExtra
```
These functions return a structure that represents the C API structure `TObjectExtra2`. An empty instance can be created using `ofx.ObjectExtra`.

### ArclengthRange functions
```matlab
ofx.arEntireRange
ofx.arSpecifiedArclengths(FromArclength, ToArclength)
ofx.arSpecifiedSections(FromSection, ToSection)
```
Return an `ArclengthRange` structure representing `TArclengthRange`.

### ExtremeStatistics
```matlab
ofx.ExtremeStatistics(values, sampleInterval)
```
Returns an `ofxExtremeStatistics` object.

### RayleighStatisticsSpecification
```matlab
ofx.RayleighStatisticsSpecification([ExtremesToAnalyse])
```
Returns a structure representing `TExtremeStatisticsSpecification` for a Rayleigh distribution.

### LikelihoodStatisticsSpecification
```matlab
ofx.LikelihoodStatisticsSpecification(Distribution, Threshold, DeclusterPeriod[, ExtremesToAnalyse])
```
Returns a structure representing `TExtremeStatisticsSpecification` for a Weibull or GPD distribution.

### RayleighStatisticsQuery
```matlab
ofx.RayleighStatisticsQuery(stormDurationHours, riskFactor)
```
Returns a structure representing `TExtremeStatisticsQuery` for a Rayleigh distribution.

### LikelihoodStatisticsQuery
```matlab
ofx.LikelihoodStatisticsQuery(stormDurationHours, confidenceLevel)
```
Returns a structure representing `TExtremeStatisticsQuery` for a Weibull or GPD distribution.

### TimeSeriesStatistics
```matlab
ofx.TimeSeriesStatistics(values, sampleInterval)
```
Returns a structure with the same fields as `TTimeSeriesStatistics`.

### EmpiricalDistribution, RainflowHalfCycles, UnorderedRainflowHalfCycles, RainflowAssociatedMean, Rratio, SpectralDensity
```matlab
ofx.EmpiricalDistribution(values)
ofx.RainflowHalfCycles(values)
ofx.UnorderedRainflowHalfCycles(values)
ofx.RainflowAssociatedMean(values)
ofx.Rratio(range, associatedMean)
ofx.SpectralDensity(times, values[, fundamentalFrequency])
```
These functions return time history summary results and can be called directly without an `ofxObject`.

### CycleHistogramBins
```matlab
ofx.CycleHistogramBins(halfCycleRanges, binSize=None)
```
Returns rainflow cycle bins from half cycle ranges. The return value is a structure array with fields `Value` and `Count`.

### AnalyseExtrema
```matlab
ofx.AnalyseExtrema(values)
```
Analyzes extrema in a list of values.

### FindLocalExtrema
```matlab
ofx.FindLocalExtrema(values)
```
Returns the indices of all local extrema in the time series `values`.

### FrequencyDomainMPM
```matlab
ofx.FrequencyDomainMPM(stormDuration, StdDev, Tz)
```
Calculates the most probable maximum for a frequency domain result. The value returned is the Rayleigh extremes MPM given by $\sigma[2\ln(T/T_z)]^{1/2}$.

### DisableModule
```matlab
ofx.DisableModule(module)
```
Disables the OrcaFlex module identified by `module` (e.g. `ofx.moduleDynamics`). Must be called before creating a model. See `C_DisableModule`.

## See Also
- [[ofxModel.md]] — MATLAB interface to an OrcaFlex model
- [[ofxObject.md]] — MATLAB interface to a model object
- [[ofxExtremeStatistics.md]] — extreme statistics analysis
