---
title: "Native External Functions"
product: "OrcFxAPI"
type: concept
topics: ["native-external-functions", "dll", "c++", "delphi", "stdcall", "TExtFnInfo", "linking", "capabilities", "thread-safety", "state-storage", "instantaneous-calculation-data"]
source_pages:
  - "../source-summaries/Externalfunctions.md"
  - "../source-summaries/Nativeexternalfunctions.md"
  - "../source-summaries/Nativeexternalfunctions,Capabilities.md"
  - "../source-summaries/Nativeexternalfunctions,Instantaneouscalculationdata.md"
  - "../source-summaries/Nativeexternalfunctions,Results.md"
  - "../source-summaries/Nativeexternalfunctions,Statestorage.md"
  - "../source-summaries/Nativeexternalfunctions,Threadsafety.md"
  - "../source-summaries/Externallycalculatedaxialstiffness.md"
  - "../source-summaries/Externallycalculatedbendstiffness.md"
  - "../source-summaries/Externallycalculatedtorsionalstiffness.md"
related_entities:
  - "../structs/TExtFnInfo.md"
  - "../structs/TExtFnResultInfo.md"
related_concepts:
  - "external-function-life-cycle.md"
  - "python-external-functions.md"
  - "external-function-results.md"
---
# Native External Functions

## What It Is

Native external functions are user-written, compiled Windows DLLs that OrcaFlex loads and calls to dynamically calculate variable data item values during simulations. You can implement them in any language that can produce Windows DLLs, with primary support for C++ and Delphi. Each DLL exports one or more functions conforming to a specific signature and calling convention; OrcaFlex calls these functions at defined points in the simulation life cycle, passing a `TExtFnInfo` structure that serves as the bidirectional communication channel.

The native approach gives you maximum performance -- compiled code runs significantly faster than interpreted Python -- but demands more programming expertise. You are responsible for memory management, type correctness, calling conventions, linking, and 32/64-bit builds. The development cycle (edit, compile, link, test) is longer than for Python external functions.

## Why It Matters

Native external functions are the right choice when execution speed matters and your external function performs substantial computation at every time step. For large models with many external function instances, or for functions with heavy numerical work (complex material models, real-time controllers, iterative solvers), the performance difference between Python and native code can determine whether a simulation completes in minutes or hours.

Native external functions also give you access to the full OrcFxAPI C interface, including functions that may not be exposed through the Python wrapper. And because they run directly in the OrcaFlex process, they impose no interpreter overhead and no cross-language marshalling cost beyond the single `TExtFnInfo` structure.

## Where It Applies

Native external functions can calculate any variable data item that supports external calculation:

- Applied loads on vessels, 6D buoys, wings, lines, and nodes
- Variable data on constraints and turbines
- Vessel primary motion and constraint imposed motion
- Turbine generator, pitch, and torque control
- Line type stiffness: axial stiffness, bend stiffness, and torsional stiffness
- Reference current speed and direction

## How It Works

### Declaration and Calling Convention

Every external function exported from the DLL must use the `__stdcall` calling convention. In C++ the canonical declaration is:

```cpp
void __stdcall ExtFn(TExtFnInfo &info);
```

In Delphi:

```delphi
procedure ExtFn(var info: TExtFnInfo); stdcall;
```

You can export any number of differently-named functions from a single DLL. OrcaFlex identifies them by name on the variable data form.

### The `TExtFnInfo` Structure

The `TExtFnInfo` struct is the sole communication channel. It is passed by reference to every call, with its `Action` field indicating which phase of the life cycle is active. The struct contains:

- **`Action`** (const int): The action code -- `eaRegisterResults`, `eaInitialise`, `eaCalculate`, `eaLogResultCreate`, `eaLogResultDestroy`, `eaDeriveResults`, `eaFinalise`, `eaStoreStateCreate`, `eaStoreStateDestroy`, `eaCalculateNominalValue`, `eaTrackCalculation`.
- **`Value`** (double): The variable data value. On `eaCalculate`, set this to your computed value. On `eaInitialise`, it holds the initial value from the data form and may be overridden.
- **`SimulationTime`** (const double): Current simulation time.
- **`NewTimeStep`** (const BOOL): `TRUE` when starting a new time step under implicit integration.
- **`ObjectHandle`** (const TOrcFxAPIHandle): Handle of the OrcaFlex object requesting the calculation.
- **`DataObjectHandle`** (const TOrcFxAPIHandle): Usually equal to `ObjectHandle`. For stiffness functions, this is the line type handle.
- **`lpObjectExtra`** (const TObjectExtra2*): Additional object information, or `NULL`.
- **`lpObjectParameters`** (const TCHAR*): Contents of the `ExternalFunctionParameters` tag.
- **`lpDataName`** (const TCHAR*): The variable data name constant (e.g., `vdnAppliedLoadX`). Use this to distinguish which component is being requested when multiple instances exist.
- **`lpDataSourceName`** (const TCHAR*): The variable data source name from the data form.
- **`lpInstantaneousCalculationData`** (const void*): Pointer to an object-specific instantaneous state structure. Only valid during `eaCalculate` and `eaTrackCalculation`. `NULL` for objects that do not provide it.
- **`lpModelDirectory`** (const TCHAR*): Directory of the current model file.
- **`lpModelFileName`** (const TCHAR*): Name of the current model file.
- **`ModelHandle`** (const TOrcFxAPIHandle): Handle of the model.
- **`UpdateDuringStatics`** (BOOL): Modifiable during `eaInitialise` for vessels, 6D buoys, wings, and line applied loads.
- **`CanResumeSimulation`** (BOOL): Set to `FALSE` during `eaInitialise` if resume is not supported.
- **`lpData`** (void*): Private working data pointer. OrcaFlex makes no use of this member. Use it to store arbitrary state.
- **`lpStateData`** (void*): For save/restore of state to simulation files. Used with `LengthOfStateData`.
- **`lpLogData`** (void*): For storing result data to simulation files. Used with `LengthOfLogData`.
- **`lpStructValue`** (void*): For multi-value returns (vessel primary motion, constraint imposed motion, turbine motion). Points to `TExternallyCalculatedImposedMotionStructValue` or `TScalarStructValue`.
- **`ResultID`** (const int): Identifies which result to derive during `eaDeriveResults`.

Members marked `const` must not be modified. To report calculation failures, call `C_RecordExternalFunctionError` rather than modifying the `Successful` member (which is private).

### Instantaneous Calculation Data

The `lpInstantaneousCalculationData` pointer gives direct access to an object's instantaneous state. The structure type depends on the object:

- 6D buoys: `TBuoyInstantaneousCalculationData` (position, velocity, angular velocity, orientation, proportion wet, fluid velocity, etc.)
- Vessels: `TVesselInstantaneousCalculationData` (position, velocity, angular velocity, orientation, plus LF/WF split variants)
- Wings: `TWingInstantaneousCalculationData`
- Line nodes: `TNodeInstantaneousCalculationData` (position, orientation, curvature in/out, segment strain, segment twist, alpha in/out, etc.)
- Constraints: `TConstraintInstantaneousCalculationData` (in-frame and out-frame position, orientation, velocity)
- Turbines: `TTurbineInstantaneousCalculationData` (generator angular velocity, blade pitch, rotor angle, wind data, etc.)

Using `lpInstantaneousCalculationData` is faster than calling `C_GetTimeHistory2`, and for bend stiffness external functions it is mandatory.

### Linking to OrcFxAPI

External function DLLs must link to the specific OrcaFlex/OrcFxAPI instance that hosts them. Do **not** link `OrcFxAPI.lib` into your DLL. Instead:

- **C++**: Include `OrcFxAPIExplicitLink.c` in your project and export the `InitializeOrcFxAPI` function (add it to your `.def` file).
- **Delphi**: Add the `ExplicitLinkOrcFxAPI` conditional define to your project options. The `InitializeOrcFxAPI` function in `OrcFxAPI.pas` is then automatically exported.

### 32-bit and 64-bit DLLs

Since the external function DLL loads directly into the OrcaFlex process, you must provide a DLL matching the bitness of OrcaFlex: 32-bit DLL for 32-bit OrcaFlex, 64-bit DLL for 64-bit OrcaFlex. To support both from a single directory, name the 64-bit DLL with a `64` suffix. For example, if your 32-bit DLL is `ExtFn.dll`, name the 64-bit version `ExtFn64.dll`. 32-bit OrcaFlex always loads `ExtFn.dll`; 64-bit OrcaFlex always loads `ExtFn64.dll` -- regardless of which name appears in the data file.

### Capability Opt-In

To maintain backward compatibility, newer OrcaFlex features must be explicitly opted into by exporting a `RegisterCapabilities` function from the DLL:

```cpp
void __stdcall RegisterCapabilities(LPDWORD lpCapabilities);
```

Supported capability flags:

| Flag | Value | Meaning |
|------|-------|---------|
| `efcUnicode` | `0x00000001` | DLL supports Unicode text. When set, `TExtFnInfoW` is passed instead of `TExtFnInfoA`. |
| `efcImplicitIntegration` | `0x00000002` | DLL supports implicit integration. Without this flag, the function is restricted to explicit integration only. |

If `RegisterCapabilities` is not exported, OrcaFlex assumes no optional capabilities are supported.

### State Storage

To support pause/resume and simulation extension, store working state in `lpStateData` during `eaStoreStateCreate` (allocate memory, copy state, set `LengthOfStateData`) and free it during `eaStoreStateDestroy`. On reload, check `lpStateData` during `eaInitialise` -- if non-`NULL`, restore state from it. Do not free this memory; OrcaFlex owns it.

### Thread Safety

External functions for lines (axial stiffness, bend stiffness) can be called concurrently from different threads. OrcaFlex maintains a thread pool for line calculations: different lines may run in different threads, but nodes within the same line always run in the same thread. Calls from your external function back to OrcFxAPI are protected by critical sections (making them thread-safe but potentially a performance bottleneck). Avoid callbacks where possible.

For Distributed OrcaFlex, the same DLL may be loaded by multiple job-processing threads in a client program on a multi-processor machine. The DLL's code and data segments are shared; your function must be fully thread-safe.

### Exception Handling

External functions must not throw exceptions. OrcaFlex cannot handle C++ exceptions thrown across the DLL boundary. Catch all exceptions internally and call `C_RecordExternalFunctionError` to report the failure to OrcaFlex.

## Key Parameters and Tradeoffs

- **Explicit vs. implicit linking**: Using `OrcFxAPIExplicitLink.c` ensures your DLL binds to the correct OrcaFlex instance at runtime rather than at link time. This is essential because multiple OrcaFlex versions may be installed.
- **`lpInstantaneousCalculationData` vs. `C_GetTimeHistory2`**: The direct data pointer is faster and required for bend stiffness. Use it whenever available. Reserve `C_GetTimeHistory2` for querying data from objects other than the calling one.
- **`lpData` for working state**: Simple pointer-based state storage is fast but requires manual memory management. Allocate in `eaInitialise`, free in `eaFinalise`. For state that survives save/load, use the `lpStateData` mechanism.
- **Capability flags**: Always register both `efcUnicode` and `efcImplicitIntegration` in modern code. Without `efcImplicitIntegration`, your function will not work with implicit integration schemes, which are increasingly the default for stiff systems.
- **Line stiffness nominal values**: The `eaCalculateNominalValue` action provides a representative stiffness for auxiliary calculations. For bend stiffness, this feeds the Euler buckling limit and should be conservative (minimum stiffness for non-isotropic cases).

## Limitations and Assumptions

- The calling order between different model objects is not defined and may change. Only within-object order (e.g., component order for applied loads, in/out order for bend moments) is guaranteed.
- `lpInstantaneousCalculationData` is only valid during `eaCalculate` and `eaTrackCalculation`. Accessing it during other actions is undefined.
- For line type objects, `eaCalculate` is never called. The action sequence is `eaInitialise`, `eaCalculateNominalValue`, `eaFinalise`.
- On multi-processor machines, your DLL may be loaded by multiple threads simultaneously. All global and static data must be protected, or avoided entirely.
- The external function must clean up the thread it runs on. If your DLL spawns its own threads, OrcFxAPI calls must originate from the thread that called the external function.

## Related

- [[external-function-life-cycle.md|External Function Life Cycle]] -- when each action occurs and what it means
- [[python-external-functions.md|Python External Functions]] -- the Python alternative for rapid development
- [[external-function-results.md|External Function Results]] -- custom result registration, logging, and derivation
- [[../structs/TExtFnInfo.md|TExtFnInfo]] -- full struct member reference
- [[../structs/TExtFnResultInfo.md|TExtFnResultInfo]] -- result registration structure
