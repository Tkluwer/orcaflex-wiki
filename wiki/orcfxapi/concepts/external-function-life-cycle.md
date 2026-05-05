---
title: "External Function Life Cycle"
product: "OrcFxAPI"
type: concept
topics: ["external-functions", "life-cycle", "initialise", "calculate", "finalise", "statics", "dynamics", "implicit-integration", "restart", "store-state", "timestep"]
source_pages:
  - "../source-summaries/Externalfunctions.md"
  - "../source-summaries/Pythonexternalfunctions.md"
  - "../source-summaries/Nativeexternalfunctions.md"
  - "../source-summaries/Nativeexternalfunctions,Statestorage.md"
  - "../source-summaries/Nativeexternalfunctions,Capabilities.md"
  - "../source-summaries/Externallycalculatedaxialstiffness.md"
  - "../source-summaries/Externallycalculatedbendstiffness.md"
  - "../source-summaries/Externallycalculatedtorsionalstiffness.md"
related_entities:
  - "../structs/TExtFnInfo.md"
  - "../structs/TExtFnResultInfo.md"
related_concepts:
  - "python-external-functions.md"
  - "native-external-functions.md"
  - "external-function-results.md"
---
# External Function Life Cycle

## What It Is

The external function life cycle is the ordered sequence of callbacks that OrcaFlex uses to manage user-written external functions throughout a simulation. Every external function -- whether written in Python or as a native C/C++ DLL -- follows the same fundamental pattern: **Prepare**, **Initialise**, **Calculate** (repeatedly), **Log/Track** (optionally), **Derive** (on demand), and **Finalise**. OrcaFlex drives this sequence automatically whenever you run a simulation that references an external function variable data source.

The life cycle is expressed through a set of named actions. In the native C API these actions appear as the `Action` field of `TExtFnInfo` (`eaInitialise`, `eaCalculate`, `eaFinalise`, and so on). In Python they correspond to well-known method names on your external function class (`Initialise`, `Calculate`, `Finalise`, etc.). The two interfaces are semantically identical; only the syntax differs.

Conceptually, the life cycle separates three phases: a one-time setup phase (registration and initialisation), a repeated computation phase (calculation and optional result logging/tracking), and a one-time teardown phase (state storage and finalisation). Understanding when each phase runs -- and under what conditions OrcaFlex may call your code more than once per time step -- is essential to writing correct external functions.

## Why It Matters

Getting the life cycle wrong produces subtle, hard-to-diagnose bugs. A function that assumes `Calculate` is called exactly once per time step will produce incorrect results under implicit integration, where OrcaFlex iterates and calls `Calculate` multiple times for the same simulation time. A function that performs time integration (e.g., a PID controller) without checking the `NewTimeStep` flag will integrate the same step repeatedly, accumulating error. A function that fails to restore state in `Initialise` will silently produce wrong results when a paused simulation is resumed.

Conversely, understanding the life cycle lets you optimize correctly. Expensive one-time computations belong in the `Initialise` method, not in `Calculate`. Coupled calculations across multiple data items can be shared through the `Workspace` (Python) or `lpData` (native) fields, since all instances of the same external function on the same object are initialised before any `Calculate` calls arrive.

## Where It Applies

The life cycle applies to every external function, regardless of what it calculates. This includes:

- Variable data items on vessels, 6D buoys, wings, lines, constraints, and turbines
- Applied loads (forces and moments, global and local)
- Line type stiffnesses: axial, bend, and torsional stiffness
- Vessel primary motion and constraint imposed motion
- Turbine generator motion, pitch control, and generator torque control
- Reference current speed and direction

Line type stiffness external functions (axial, bend, torsional) have special behaviour: they are always updated during statics, whereas most other external function types only update during statics if they explicitly opt in by setting `UpdateDuringStatics` to `TRUE`.

## How It Works

### Phase 1: Preparation and Registration

When a simulation starts, OrcaFlex loads your external function module or DLL into its process. If you export custom results, the registration callback runs first, before any initialisation. In Python this is the `RegisterResults` method; in native code it is the `eaRegisterResults` action. Results must be registered here because OrcaFlex needs to know what results exist before any calculation begins.

### Phase 2: Initialisation

OrcaFlex then calls the initialisation callback once per external function instance. The `SimulationTime` is set to `-Build-up duration` (a negative value indicating pre-simulation), and the `Value` field contains the **initial value** from the variable data form. You may override this value. This is the right place to:

- Allocate working data structures
- Read object parameters or tags
- Check for stored state data from a previously saved simulation and restore it
- Set `UpdateDuringStatics` to `TRUE` if you need statics updates (for eligible object types)
- Set `CanResumeSimulation` to `FALSE` if your function cannot support pause/resume

For line type stiffness functions, the line type object itself receives an `eaInitialise` call followed by an `eaCalculateNominalValue` call, both before any node-level initialisation. The nominal value provides a representative stiffness for auxiliary calculations (such as the Euler buckling limit for bend stiffness).

### Phase 3: Statics Calculation

Unlike most external functions, line stiffness functions (axial, bend, torsional) are always updated during the statics phase. For vessels, 6D buoys, wings, and line applied loads, updates during statics are optional and controlled by the `UpdateDuringStatics` flag. During statics you typically want to disable history-dependent effects (hysteresis, rate dependence) since statics is a quasi-static equilibrium solve, not a time-marching process. You can detect the statics phase by calling `C_GetModelState` -- it returns `msCalculatingStatics` during this phase.

### Phase 4: Dynamics Calculation (the main loop)

Once statics converges, the time-marching dynamics phase begins. At each external function update interval, OrcaFlex calls `Calculate`. This is where your function computes and returns the variable data value.

**Implicit integration.** When the simulation uses implicit integration, OrcaFlex may call `Calculate` multiple times for the same time step as it iterates toward a converged solution. The `NewTimeStep` flag is `TRUE` only on the first call of a new time step. For functions that perform time integration internally (PID controllers, rate-dependent models), you must only advance your internal state when `NewTimeStep` is `TRUE`. The `Value` field is preserved between repeated calls to `Calculate` within the same time step, so you only need to assign it when it changes.

**Calling order.** For a given model object, externally calculated data items are always called in the same order each time. The ordering between different model objects is not defined and may change between runs. For coupled data items the calling order is specified: reference current speed before direction; applied loads on 6D buoys and vessels in left-to-right, top-to-bottom form order; node applied loads in x, y, z, x-moment, y-moment, z-moment order; and bend moment components in x-in, y-in, x-out, y-out order.

### Phase 5: Result Logging and Tracking

If your function generates custom results, OrcaFlex calls the logging callback at each log interval after `Calculate`. In Python this is `LogResult`; in native code it is `eaLogResultCreate` followed by `eaLogResultDestroy`. For bend stiffness tracking external functions, `TrackCalculation` (Python) or `eaTrackCalculation` (native) is called instead of `eaCalculate` at each logging interval, providing node instantaneous calculation data.

### Phase 6: Derivation (on demand)

When a user queries a custom result (e.g., by graphing it in the OrcaFlex GUI or through the API), OrcaFlex calls the derivation callback -- `DeriveResult` in Python, `eaDeriveResult` in native code -- once for each log sample in the query period. The previously logged data is provided, along with the result ID, and your function computes and returns the final result value.

### Phase 7: Finalisation

When the simulation is reset (or when OrcaFlex shuts down), the finalisation callback runs. If the simulation is being saved, the state storage callback (`StoreState` in Python, `eaStoreStateCreate`/`eaStoreStateDestroy` in native) runs before finalisation. Finalisation should release any resources your function allocated -- file handles, memory, external library references. In Python this is often unnecessary since the garbage collector handles cleanup, but native functions must free memory explicitly.

### Restart and Resume

OrcaFlex can pause a simulation mid-run and resume it later, or extend a completed simulation. To support this, your external function must store its working state (integrator values, accumulated statistics, etc.) to the simulation file. When a saved file is reloaded, the state data is passed to `Initialise` for restoration. If your function genuinely cannot store state (e.g., because it depends on an external DLL that does not expose internals), set `CanResumeSimulation` to `FALSE` during initialisation. OrcaFlex will then prevent the user from resuming simulations that use that function.

## Key Parameters and Tradeoffs

- **UpdateDuringStatics**: Enabling this lets your function influence the statics solution, which can be important for stiffness functions or equilibrium-dependent loads. However, history-dependent effects must be suppressed during statics to avoid polluting the quasi-static solution.
- **NewTimeStep awareness**: Functions that ignore `NewTimeStep` will work correctly under explicit integration but break under implicit integration. Always gate internal state advancement on `NewTimeStep`.
- **Workspace / lpData sharing**: Sharing computations across multiple instances of the same function (e.g., all components of an applied load vector) improves performance but requires careful keying to avoid collisions with other external functions in the same model.
- **Nominal values for stiffness functions**: The nominal value call (`eaCalculateNominalValue`) provides a representative stiffness used for auxiliary calculations. For non-isotropic bend stiffness, return the minimum value to be conservative in Euler buckling checks.

## Limitations and Assumptions

- The calling order between different model objects is explicitly undefined and may change between runs or even between time steps. Do not depend on it unless OrcaFlex documentation specifically defines it for your use case.
- For line objects, different nodes in the same line are always processed in the same thread, but different lines may be processed in different threads concurrently. Your external function must be thread-safe if used with line objects.
- The nominal value call for line type stiffness functions uses different instancing: `ObjectHandle` refers to a line type, not a node. The full action sequence for line type objects is `eaInitialise`, `eaCalculateNominalValue`, `eaFinalise` -- `eaCalculate` is never called with a line type handle.
- Python modules, once imported, cannot be re-imported into the same Python interpreter instance. If you rename, add, or remove classes or functions from your module, you must restart OrcaFlex. Changes to code within an existing function are picked up automatically.

## Related

- [[python-external-functions.md|Python External Functions]] -- implementing the life cycle as Python class methods
- [[native-external-functions.md|Native External Functions]] -- implementing the life cycle as C/C++ DLL callbacks
- [[external-function-results.md|External Function Results]] -- the results sub-cycle (register, log, derive)
- [[../structs/TExtFnInfo.md|TExtFnInfo]] -- the central C struct carrying action and state through the life cycle
