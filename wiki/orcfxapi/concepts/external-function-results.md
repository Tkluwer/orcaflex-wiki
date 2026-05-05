---
title: "External Function Results"
product: "OrcFxAPI"
type: concept
topics: ["external-functions", "results", "custom-results", "register-results", "log-result", "derive-result", "external-result-text"]
source_pages:
  - "../source-summaries/Externalfunctions.md"
  - "../source-summaries/Pythonexternalfunctions.md"
  - "../source-summaries/Pythonexternalfunctions,ExternalFunctionInfo.md"
  - "../source-summaries/Nativeexternalfunctions.md"
  - "../source-summaries/Nativeexternalfunctions,Results.md"
related_entities:
  - "../structs/TExtFnInfo.md"
  - "../structs/TExtFnResultInfo.md"
related_concepts:
  - "external-function-life-cycle.md"
  - "python-external-functions.md"
  - "native-external-functions.md"
---
# External Function Results

## What It Is

External function results are a mechanism that allows your external function to produce custom result variables that can be graphed, tabulated, and queried through the OrcaFlex API exactly like built-in OrcaFlex results. Instead of only returning variable data values for the simulation engine, your external function can register, log, and later derive arbitrary result quantities -- line stress from a custom material model, accumulated damage, controller effort, clearance distances, or any other quantity you want to track over time.

The system works in three stages: **registration** (declaring what results exist before simulation starts), **logging** (storing raw calculation data at each log interval during the simulation), and **derivation** (computing the final result value from logged data when a user queries it). This separation of logging from derivation is deliberate: it lets you store compact intermediate data during the simulation and defer expensive post-processing until results are actually requested.

## Why It Matters

Without external results, your external function is a black box -- OrcaFlex uses its output internally, but you cannot inspect what happened. External results make your function's behaviour visible, auditable, and plottable. This is critical for debugging (did my controller saturate?), for validation (does my custom stiffness model produce realistic stress?), and for reporting (what was the peak load on my thruster?).

The deferred derivation model also saves simulation file space and runtime. You store only the raw data needed for later computation, not pre-computed result arrays. The derivation runs only when a result is actually queried, and only for the queried time range.

## Where It Applies

Any external function can produce external results, regardless of what it calculates or which language it is written in (Python or native C/C++). Typical use cases include:

- A PID controller external function that reports control effort and error signals
- A dynamic positioning system external function that reports individual thruster demands
- A line stiffness external function that reports derived stress or strain
- A vessel clearance external function that reports minimum distance to neighbouring structures
- A wing angle external function that reports depth error and control surface deflection

External function results are only available once a model has begun dynamic simulation. They are not produced during statics.

## How It Works

### Stage 1: Registration

Before any calculation begins, OrcaFlex calls the registration callback to learn what results your function provides. This happens before the `Initialise` call.

In **Python**, you implement the `RegisterResults` method and assign a list of dictionaries to `info.ExternalResults`. Each dictionary must contain three keys:

- `"ID"` (int): A unique integer identifier for this result. OrcaFlex passes this ID back during derivation so you know which result to compute.
- `"Name"` (str): The display name shown in the OrcaFlex Select Results form and used when querying the result through the Python API.
- `"Units"` (str): The units string, either a custom string or one of OrcaFlex's unit codes. Unit codes like `"LL/TT"` are automatically converted to the current unit system (e.g., `"m/s"` in SI, `"ft/s"` in US units).

```python
def RegisterResults(self, info):
    info.ExternalResults = [
        {"ID": 1, "Name": "Control effort", "Units": "FF"},
        {"ID": 2, "Name": "Position error", "Units": "LL"},
    ]
```

Available unit codes include: `FF` (Force), `LL` (Length), `MM` (Mass), `TT` (Time), `$E` (Energy), `$S` (Stress), `$P` (Power), `1/TT` (Frequency), and `degT` (Temperature). Combine them for derived units: `"LL/TT"` for velocity, `"FF/LL$^2$"` for pressure. A special case: if the units string is `"deg"`, OrcaFlex applies range jump suppression for angular results that wrap around at 360 degrees.

In **native code**, registration occurs when `info.Action` equals `eaRegisterResults`. Call `C_RegisterExternalFunctionResult` once per result, passing a `TExtFnResultInfo` struct populated with the result ID, name (`lpName`), and units code (`lpUnits`). The struct uses wide-character strings (`LPCWSTR`).

### Stage 2: Logging

During simulation, at each log interval, OrcaFlex calls the logging callback after `Calculate`. Your function stores whatever raw data is needed for later derivation.

In **Python**, implement `LogResult` and assign a string to `info.LogData`. JSON encoding via the built-in `json` module is recommended -- it produces compact, human-readable strings and is fast enough for most use cases.

```python
def LogResult(self, info):
    raw = {"effort": self.lastEffort, "error": self.lastError}
    info.LogData = json.dumps(raw)
```

In **native code**, OrcaFlex calls with `eaLogResultCreate`, then `eaLogResultDestroy`. During `eaLogResultCreate`, allocate memory and assign it to `lpExtFnInfo->lpLogData`, copy your data into it, and set `lpExtFnInfo->LengthOfLogData` to the byte count. During `eaLogResultDestroy`, free the allocated memory. Alternatively, you can reuse an existing block of memory -- OrcaFlex simply reads whatever `lpLogData` points to at the time of the call.

For **tracking external functions** (used with bend stiffness variable data sources), the `TrackCalculation` method (Python) or `eaTrackCalculation` action (native) replaces `Calculate` at each logging interval. The `InstantaneousCalculationData` is populated, and `LogResult` / `eaLogResultCreate` follows as usual.

### Stage 3: Derivation

When a user queries an external result (through the OrcaFlex GUI or API), OrcaFlex calls the derivation callback once for each log sample in the query period.

In **Python**, implement `DeriveResult`. The `info.ResultID` tells you which result to compute. The `info.LogData` contains the string you stored during logging. Additional query parameters supplied by the user are available as `info.ObjectExtra.ExternalResultText`. Return the computed value by setting `info.Value`.

```python
def DeriveResult(self, info):
    raw = json.loads(info.LogData)
    if info.ResultID == 1:
        info.Value = raw["effort"]
    elif info.ResultID == 2:
        info.Value = raw["error"]
```

In **native code**, `eaDeriveResults` provides `lpLogData` (the stored bytes), `LengthOfLogData`, `ResultID`, and a `TObjectExtra2` with the `ExternalResultText` string. Set `lpExtFnInfo->Value` to the derived result.

### Tracking External Functions

A tracking external function is a specialized variant used within line type stiffness variable data sources. Instead of `Calculate`, it implements `TrackCalculation` (Python) or receives `eaTrackCalculation` (native) at each logging interval. The `InstantaneousCalculationData` is populated with the node's state on each call, and the function can accumulate data across multiple nodes of the same line type before `LogResult` is called. The native bend stiffness external function example demonstrates this pattern for computing line stress from node bend moments and curvatures.

## Key Parameters and Tradeoffs

- **What to log vs. what to derive**: Store the minimum raw data needed. For a controller, log the error and effort; derive statistics (peak, RMS) during derivation. This keeps simulation files smaller and the derivation fast enough for interactive plotting.
- **Result IDs**: Use meaningful named constants in your code (e.g., `RESULT_EFFORT = 1`) to avoid magic numbers. The ID namespace is per-DLL or per-Python-module; collisions with other external functions are not an issue since each function registers its own results independently.
- **JSON for logged data**: JSON is the recommended format for Python. For native code, raw binary structs are more efficient but less portable. Choose based on your performance and debugging needs.
- **ExternalResultText**: This user-supplied string, set on the results query form, lets you parameterize derivation without re-running the simulation. For example, pass a threshold value or a component selector.

## Limitations and Assumptions

- External function results are only available from dynamic simulation data. They cannot be queried from a model that has not yet run dynamics.
- Results derivation is called once per log sample. If you have millions of log samples, derivation can be slow. Consider pre-computing and storing final values during logging if interactivity is critical.
- The derivation code must be deterministic: given the same `LogData` and the same `ResultID`, it must always produce the same `Value`. OrcaFlex may call derivation multiple times for the same sample (e.g., when refreshing a graph).
- In native code, you are responsible for allocating and freeing `lpLogData` memory. A leak in `eaLogResultCreate` (failing to free in `eaLogResultDestroy`) will grow the simulation's memory footprint over time.
- Tracking external functions receive `TrackCalculation` for each node, twice (once per half-segment for bend stiffness), before `LogResult`. Make sure your data accumulation logic accounts for this double call per node.

## Related

- [[external-function-life-cycle.md|External Function Life Cycle]] -- where registration, logging, and derivation fit in the call sequence
- [[python-external-functions.md|Python External Functions]] -- the Python implementation of the results interface
- [[native-external-functions.md|Native External Functions]] -- the native C/C++ implementation of the results interface
- [[../structs/TExtFnResultInfo.md|TExtFnResultInfo]] -- the C struct for registering results
- [[../structs/TExtFnInfo.md|TExtFnInfo]] -- the central struct carrying log data, result IDs, and derivation context
