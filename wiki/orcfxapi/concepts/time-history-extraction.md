---
title: "Time History Extraction"
product: "OrcFxAPI"
type: concept
topics: ["time-history", "results", "post-processing", "GetTimeHistory2"]
source_pages:
  - "orcfxapi/source-summaries/Typicaluse.md"
  - "orcfxapi/source-summaries/Pythoninterface,Results.md"
  - "orcfxapi/source-summaries/MATLABinterface,Results.md"
related_entities:
  - "orcfxapi/c-api/C_GetTimeHistory2.md"
  - "orcfxapi/c-api/C_GetMultipleTimeHistories.md"
  - "orcfxapi/c-api/C_GetNumOfSamples.md"
  - "orcfxapi/c-api/C_GetSampleTimes.md"
  - "orcfxapi/c-api/C_GetStaticResult2.md"
  - "orcfxapi/c-api/C_GetVarID.md"
  - "orcfxapi/python/ObjectExtra.md"
  - "orcfxapi/python/Period.md"
related_concepts:
  - "orcfxapi/concepts/model-states.md"
  - "orcfxapi/concepts/model-building.md"
---
# Time History Extraction

## What It Is

Time history extraction is the primary mechanism for retrieving simulation results from an OrcaFlex model through the API. After a simulation has been run (or loaded from a `.sim` file), each object holds time series data for many result variables. The API provides functions to extract these time series into numeric arrays that your code can process: plotting, statistical analysis, report generation, or feeding into other engineering tools.

The core function is `C_GetTimeHistory2` in the C API, surfaced as the `TimeHistory` method in Python and MATLAB. It retrieves a single result variable for a single object across a specified time range. For efficiency when extracting multiple variables, `C_GetMultipleTimeHistories` retrieves several variables in one call.

## Why It Matters

Time history extraction is the bridge between OrcaFlex's simulation engine and your downstream analysis. Every post-processing workflow depends on it. Getting it right -- specifying the correct variable name, the right time period, the appropriate object extra parameters, and allocating sufficient memory -- is essential for correct results. Common mistakes include: requesting a variable that does not exist for the given object type, using the wrong object extra (e.g., requesting an arc-length-dependent result without specifying the arc length), or misinterpreting the time array for a specified sub-period.

## Where It Applies

Time history extraction is used in:
- **Post-processing**: loading `.sim` files and extracting result time series for analysis and plotting
- **Real-time monitoring**: extracting static results (equivalent to calling with `pnStaticState` period) after each statics recalculation
- **Parametric studies**: extracting a specific result variable across many model variants and comparing
- **Automated reporting**: generating formatted tables and charts from simulation outputs

Result extraction is valid when the model is in `msSimulationStopped` (for full time histories), `msInStaticState` (for static results only), or `msSimulationStoppedUnstable` (for partial results up to the instability point).

## How It Works

### The Core Workflow

The typical post-processing sequence in C:

```c
// 1. Create model and load simulation
HANDLE model = C_CreateModel(NULL, &status);
C_LoadSimulation(model, "MyFile.sim", &status);

// 2. Get the object handle
HANDLE line = C_ObjectCalled(model, "Line1", &status);

// 3. Get sample count and sample times
int numSamples;
C_GetNumOfSamples(line, NULL, NULL, &numSamples, &status);

// 4. Allocate output array
double *values = malloc(numSamples * sizeof(double));

// 5. Get the VarID from the variable name
int varID;
C_GetVarID(model, "Effective Tension", &varID, &status);

// 6. Specify the period (whole simulation)
TPeriod period;
period.PeriodNum = pnWholeSimulation;

// 7. Extract the time history
TObjectExtra2 objExtra;
objExtra.ExtraType = etArcLength;
objExtra.ArcLength = 34.5;
C_GetTimeHistory2(line, &objExtra, &period, varID, values, &status);

// 8. Get the corresponding time values
double *sampleTimes = malloc(numSamples * sizeof(double));
C_GetSampleTimes(line, NULL, NULL, sampleTimes, &status);
```

### Variable Identification

Result variables are identified by name. The valid names for an object can be obtained programmatically:

```python
resultVars = myobject.vars(ResultType.TimeHistory, objectExtra)
```

Or they can be looked up in the OrcaFlex GUI: the select results form lists all available variables for each object type. Variable names must match exactly.

The variable name is converted to a `VarID` (integer) via `C_GetVarID`. In Python/MATLAB, this conversion is handled internally -- you always use the string name.

### The Period Parameter

The `TPeriod` structure specifies which time range to extract:

| PeriodNum | Meaning |
|---|---|
| `pnWholeSimulation` | All sample times from simulation start to stop |
| `pnStaticState` | Static state results only (equivalent to calling `C_GetStaticResult2`) |
| `pnSpecifiedPeriod` | A user-defined sub-range using `From` and `To` fields |

In Python, period defaults depend on model state:
- `msInStaticState`: defaults to `Period(PeriodNum.StaticState)`
- `msSimulationStopped`: defaults to `Period(PeriodNum.WholeSimulation)`

Specified periods use `SpecifiedPeriod(fromTime, toTime)`:
```python
results = line.TimeHistory("Bend Moment", OrcFxAPI.SpecifiedPeriod(-1.5, 3.4), OrcFxAPI.oeArcLength(34.5))
```

### The ObjectExtra Parameter

`TObjectExtra2` (or `ObjectExtra` in Python/MATLAB) specifies *where* on the object the result is requested. This is needed for objects with spatial extent (lines) and for results that depend on a specific location:

| Extra Type | Use Case |
|---|---|
| `etNone` / `oeNone` | Results that apply to the whole object (NULL in C) |
| `etEndA` / `oeEndA` | Line end A results |
| `etEndB` / `oeEndB` | Line end B results |
| `etArcLength` / `oeArcLength(length)` | Results at a specific arc length along a line |
| `etNode` / `oeNode(index)` | Results at a specific node or section |
| `etSupport` / `oeSupport(index)` | Support-specific results |
| `etCoordinates` / `oeCoordinates(x, y, z)` | Results at a specified 3D coordinate |
| `etRigidBody` | Rigid body results |

If the result variable does not require additional specification (e.g., vessel CG position), pass `None` or omit the parameter.

### Sample Times

Each time history array is accompanied by a corresponding array of simulation times. `C_GetSampleTimes` returns these. In Python:

```python
sampleTimes = model.SampleTimes()           # all sample times
sampleTimes = model.SampleTimes(period)     # for a specific period
```

The number of samples can be obtained via `C_GetNumOfSamples` or, in Python, `len(timeHistory)`.

### Multiple Variables at Once

`C_GetMultipleTimeHistories` is more efficient than calling `C_GetTimeHistory2` repeatedly when you need many variables for the same object and period. It retrieves multiple variables in a single call, reducing the overhead of parameter validation and memory allocation.

### Range Graphs

For line objects, range graphs provide the spatial profile of a variable at each time step -- the minimum, maximum, mean, and standard deviation across the line. The `RangeGraph` method works similarly to `TimeHistory` but adds an arc length range parameter and returns a structure with `Min`, `Max`, `Mean`, and `StdDev` arrays:

```python
RangeGraphResults = line.RangeGraph("Curvature")
max_values = RangeGraphResults.Max
```

## Key Parameters & Tradeoffs

- **Single vs. multiple extraction**: `C_GetTimeHistory2` is simplest for one variable. Use `C_GetMultipleTimeHistories` when extracting multiple variables from the same object and period -- it reduces API call overhead.
- **Memory allocation**: In C, you must allocate the `lpValues` array before calling `C_GetTimeHistory2`. The required size is `C_GetNumOfSamples`. In Python/MATLAB, allocation is handled automatically.
- **Specified period vs. whole simulation**: Extracting a sub-period reduces memory usage but requires knowing the exact time bounds. The sample times array for a sub-period starts at the first sample within the range, not at the from-time -- use the returned sample times, not assumed ones.
- **Arc length results**: For line results that vary along the line (bend moment, curvature, effective tension), you must specify an arc length via `ObjectExtra`. Omitting it or using `None` will produce an error or meaningless results.
- **Result availability**: Not all result variables are available for all object types or in all model states. Use `vars()` to query availability programmatically.

## Limitations & Assumptions

- **Memory**: Large simulations with many samples can produce very large time history arrays (millions of doubles). In C, manage memory carefully. In Python/MATLAB, be aware of memory pressure when loading multiple large time histories simultaneously.
- **Performance**: Each `C_GetTimeHistory2` call involves internal data retrieval and copying. For bulk extraction, batch calls with `C_GetMultipleTimeHistories` are faster. The overhead is most significant when extracting many short time histories.
- **Unstable simulations**: When the model is in `msSimulationStoppedUnstable`, results are only available up to the time step where the solver diverged. The number of samples will be less than the full simulation length. Results beyond that point are undefined.
- **Dynamic results during statics**: When the model is in `msInStaticState`, only static results are available (using `pnStaticState` period). Attempting to extract dynamic time histories will fail.
- **Frequency domain results**: `C_GetTimeHistory2` is for time domain results. Frequency domain results require different functions (`C_GetFrequencyDomainResults`, `C_GetFrequencyDomainResultsFromProcess`).

## Related

- [[../c-api/C_GetTimeHistory2.md|C_GetTimeHistory2]] -- C API function reference
- [[../c-api/C_GetMultipleTimeHistories.md|C_GetMultipleTimeHistories]] -- efficient bulk extraction
- [[../c-api/C_GetNumOfSamples.md|C_GetNumOfSamples]] -- determining array sizes before extraction
- [[../c-api/C_GetSampleTimes.md|C_GetSampleTimes]] -- retrieving the corresponding time values
- [[../c-api/C_GetStaticResult2.md|C_GetStaticResult2]] -- equivalent to calling with `pnStaticState`
- [[../c-api/C_GetVarID.md|C_GetVarID]] -- converting variable names to IDs
- [[../python/ObjectExtra.md|ObjectExtra (Python)]] -- Python helper for specifying result location
- [[../python/Period.md|Period (Python)]] -- Python helper for specifying time periods
- [[model-states.md]] -- which states permit result extraction and what results are available
- [[model-building.md]] -- building models from which results will later be extracted
