---
title: "Python External Functions"
product: "OrcFxAPI"
type: concept
topics: ["python-external-functions", "ExternalFunctionInfo", "InstantaneousCalculationData", "initialise", "calculate", "store-state", "finalise", "performance", "debugging", "workspace"]
source_pages:
  - "../source-summaries/Externalfunctions.md"
  - "../source-summaries/Pythonexternalfunctions.md"
  - "../source-summaries/Pythonexternalfunctions,ExternalFunctionInfo.md"
  - "../source-summaries/Pythonexternalfunctions,InstantaneousCalculationData.md"
related_entities:
  - "../structs/TExtFnInfo.md"
  - "../structs/TExtFnResultInfo.md"
related_concepts:
  - "external-function-life-cycle.md"
  - "native-external-functions.md"
  - "external-function-results.md"
---
# Python External Functions

## What It Is

Python external functions are user-written Python classes that OrcaFlex can call to dynamically calculate variable data item values during a simulation. Instead of specifying a static value or a time history for a data item, you point OrcaFlex at a Python module and class, and OrcaFlex instantiates your class and calls its methods at the appropriate points in the simulation life cycle.

The system is class-based: you write a Python module containing one or more external function classes, each with a specific set of optional methods (`Initialise`, `Calculate`, `StoreState`, `Finalise`, plus `RegisterResults`, `LogResult`, `DeriveResult`, and `TrackCalculation` for results). OrcaFlex provides an `info` object of type `ExternalFunctionInfo` to each method, which serves as the bidirectional communication channel -- your code reads model state from it and writes calculated values back to it.

The Python approach trades raw execution speed for development speed. There is no compilation step, no memory management burden, and no linking complexity. A reasonably sophisticated external function can be written in a few lines of Python. However, interpreted Python runs slower than compiled C/C++, so Python external functions are less suitable when the calculation is heavy and simulation time is critical.

## Why It Matters

For many OrcaFlex users, Python external functions are the most accessible path to custom behaviour. Scenarios like PID controllers, dynamic positioning thruster allocation, rate-dependent line stiffness, and custom applied loads become straightforward to implement. The rapid write-test-modify cycle (edit the `.py` file, re-run the simulation -- no recompilation) dramatically shortens development time compared to native DLLs.

Python external functions also serve as a natural prototyping platform: develop and validate the logic in Python, then port to C++ if performance becomes an issue. The `ExternalFunctionInfo` interface closely mirrors the C `TExtFnInfo` struct, making this transition relatively mechanical.

## Where It Applies

Python external functions can be used anywhere an external function variable data source is supported:

- Applied loads (forces and moments) on vessels, 6D buoys, and nodes
- Variable data on wings, constraints, and turbines
- Vessel primary motion and constraint imposed motion
- Turbine generator and blade pitch motion
- Reference current speed and direction

Python external functions require that the bitness of Python and OrcaFlex match: 64-bit OrcaFlex needs 64-bit Python, 32-bit needs 32-bit. The `OrcFxAPI` module is imported implicitly into your external function's Python environment by the host OrcaFlex process.

## How It Works

### Module and Class Structure

You write a Python file (the external function module) containing a class with any of the well-known method names. To use it in OrcaFlex, you create an external function data source, set its file name to your module's path, and select the class from the function name dropdown. OrcaFlex sets up a dedicated Python interpreter, imports both `OrcFxAPI` and your module, and creates one instance of your class for each data item that uses it.

If the same class is used for all three force components of an applied load, OrcaFlex creates three separate instances -- one for X, one for Y, one for Z. If you add a second applied load row using the same class, you get six instances total for that object.

### The `info` Object (ExternalFunctionInfo)

Every method receives an `info` parameter of type `ExternalFunctionInfo`. This is the Python equivalent of the C `TExtFnInfo` struct, created by OrcaFlex in the Python namespace. Key attributes include:

- **`Value`** (read/write `float`): The externally calculated value. Set this in `Calculate` to return your result. Preserved between repeated `Calculate` calls within the same implicit integration time step.
- **`StructValue`** (read/write): For multi-value returns (vessel primary motion, constraint imposed motion, turbine motion). Contains an `ExternallyCalculatedImposedMotion` or `ExternallyCalculatedScalarImposedMotion` instance.
- **`SimulationTime`** (read-only `float`): Current simulation time.
- **`NewTimeStep`** (read-only `bool`): `True` when starting a new time step under implicit integration.
- **`Model`** (read-only): An OrcFxAPI `Model` instance for the running model. Use this to query data items via the Python API.
- **`ModelObject`** (read-only): The `OrcaFlexObject` that owns this external function instance.
- **`DataModelObject`** (read-only): Usually the same as `ModelObject`. For line stiffness functions, this is the line type object while `ModelObject` is the line node.
- **`InstantaneousCalculationData`** (read-only): Object-specific state data (position, velocity, orientation, etc.). The type depends on the object: 6D buoy, vessel, wing, node, constraint, or turbine. `None` if the object does not provide this data.
- **`Workspace`** (read/write `dict`): A model-wide shared dictionary for coordinating multiple instances. Key your entries carefully to avoid collisions with other external functions.
- **`ObjectExtra`** (read-only): Additional object-specific information, such as wing name for a 6D buoy.
- **`ObjectParameters`** (read-only): Contents of an `ExternalFunctionParameters` tag on the model object, parsed into a Python dict. Supports plain text, JSON, and YAML formats.
- **`StateData`** (read/write `str` or `bytes`): Used in `StoreState` to save working state and in `Initialise` to restore it.
- **`UpdateDuringStatics`** (read/write `bool`): Set to `True` during `Initialise` to opt into statics updates (vessels, 6D buoys, wings, line applied loads only).
- **`CanResumeSimulation`** (read/write `bool`): Set to `False` during `Initialise` if your function cannot support simulation resume.

### Instantaneous Calculation Data

The `InstantaneousCalculationData` attribute provides direct access to an object's instantaneous state without calling `TimeHistory`. For a 6D buoy you get `Position`, `Velocity`, `AngularVelocity`, `Orientation`, `ProportionWet`, `WettedCentroidPosition`, `FluidVelocity`, and `FluidDensity`. For a line node you get `Position`, `NodeOrientation`, `OrientationIn`, `OrientationOut`, `Velocity`, `AngularVelocity`, `AlphaIn`, `AlphaOut`, `CurvatureIn`, `CurvatureOut`, `NodeArcLength`, `SegmentStrain`, `SegmentTwist`, and more. Vessel data splits into low-frequency (LF) and wave-frequency (WF) components. All vector attributes are Python tuples of three elements; orientation matrices are nested tuples (3x3).

### Instance Sharing and Performance

A common performance pattern is to compute all components of a vector quantity (e.g., all six components of an applied load) when the first component is requested, store the results in `info.Workspace`, and have subsequent component calls simply retrieve the pre-computed values. This avoids redundant computation across instances. Do as much preparation as possible in `Initialise` or the class constructor (`__init__`), caching frequently used values as object attributes.

### State Storage

The `StoreState` method is called when a simulation is saved. Return your working state as a string (JSON is recommended) via `info.StateData`. When the simulation is reloaded, `Initialise` can read `info.StateData` and restore the state. If you cannot store state, set `info.CanResumeSimulation = False` in `Initialise`.

### Debugging and Error Handling

Python `stdout` and `stderr` are redirected to the OrcaFlex external code output window. Errors raised in your code stop the simulation and appear in that window. However, errors during module import occur before output redirection and are not visible in OrcaFlex. Always test-import your module in a Python console first to catch syntax errors. For runtime debugging, create a test harness that instantiates your class with a mock `info` object. Note that on multi-threaded line calculations, print output from non-main threads may be omitted from the external code output window.

## Key Parameters and Tradeoffs

- **Python vs. native**: Python offers rapid development and easy debugging; native DLLs offer higher execution speed. Consider Python first, port to C++ only if profiling shows it is necessary.
- **Workspace coordination**: Shared workspace avoids redundant computation but requires disciplined key naming. Use a unique prefix based on your function name.
- **JSON for state and log data**: The `json` module is the recommended serialization format for both `StateData` and `LogData`. It is built-in, fast enough, and produces human-readable output.
- **ObjectParameters formats**: Plain text (name=value pairs), JSON, and YAML are all supported. YAML is the most expressive for complex parameter data but requires the `yaml` Python package.

## Limitations and Assumptions

- Python external functions are single-threaded per instance, but OrcaFlex may call different instances from different threads (for line objects). Your class-level state must be thread-safe, or you must use `Workspace` with proper synchronization.
- Once imported, Python does not allow re-importing a module into the same interpreter. Restart OrcaFlex after renaming, adding, or removing classes or top-level functions. Changes to code within an existing class are re-interpreted on each simulation run.
- For externally calculated primary motion, the `StructValue` must not change during a single implicit integration time step. Only assign it when `info.NewTimeStep` is `True`.
- The `InstantaneousCalculationData` attribute is `None` for model objects that do not provide instantaneous state. Check for `None` before accessing its attributes.

## Related

- [[external-function-life-cycle.md|External Function Life Cycle]] -- when each method is called and what it should do
- [[native-external-functions.md|Native External Functions]] -- the C/C++ DLL equivalent
- [[external-function-results.md|External Function Results]] -- registering, logging, and deriving custom results
- [[../structs/TExtFnInfo.md|TExtFnInfo]] -- the C struct that `ExternalFunctionInfo` mirrors
