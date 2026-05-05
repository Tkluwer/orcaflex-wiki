---
title: "Error Handling"
product: "OrcFxAPI"
type: concept
topics: ["error-handling", "api-fundamentals", "status-codes"]
source_pages:
  - "orcfxapi/source-summaries/Errorhandling.md"
  - "orcfxapi/source-summaries/Typicaluse.md"
  - "orcfxapi/source-summaries/Pythoninterface,Runningmodels.md"
  - "orcfxapi/source-summaries/MATLABinterface,Runningmodels.md"
related_entities:
  - "orcfxapi/c-api/C_GetLastErrorString.md"
  - "orcfxapi/python/Model.md"
  - "orcfxapi/matlab/ofxModel.md"
related_concepts:
  - "orcfxapi/concepts/model-building.md"
  - "orcfxapi/concepts/thread-safety.md"
---
# Error Handling

## What It Is

Every function in the OrcFxAPI C library shares a common error reporting mechanism built around a status code parameter. Each function accepts an `int *lpStatus` output parameter. The function writes a status value into the integer pointed to: `stOK` (zero) on success, or a non-zero error code on failure. When a call fails, all other outputs from that call -- return values and output parameters -- are undefined and must not be used.

A separate function, `C_GetLastErrorString`, retrieves a human-readable text description of the most recent error. This description is a C string that can be logged or displayed to aid debugging.

In the Python and MATLAB interfaces, this mechanism is wrapped: C-level status codes are automatically converted into language-native exceptions. If an API call fails, the Python interface raises an `OrcFxAPIError` exception, and the MATLAB interface throws a MATLAB error. The exception or error message contains the same text that `C_GetLastErrorString` would return.

## Why It Matters

Checking the status after every API call is essential for robust code. A single unhandled error can cascade: if a function that loads a simulation file fails silently, subsequent calls to extract results will operate on undefined data, potentially producing garbage numbers or crashes. The API does not enforce error checking -- it is entirely the caller's responsibility.

In the C API, the pattern is explicit and manual. In Python and MATLAB, exceptions mean that unhandled errors will halt execution at the point of failure, which is safer but still requires disciplined exception handling around blocks of API calls.

## Where It Applies

Error handling applies universally. Every OrcFxAPI function uses the `lpStatus` mechanism in C, and every Python/MATLAB method on `Model`, `OrcaFlexObject`, `ofxModel`, or `ofxObject` can raise an exception on failure. This includes:
- Model creation and destruction
- File I/O (loading/saving data and simulation files)
- Object creation and data assignment
- Calculation (statics, dynamics, batch scripts)
- Result extraction (time histories, range graphs, statistics)
- Thread affinity management

## How It Works

### C API Pattern

```c
int status;
C_LoadData(ModelHandle, "MyFile.dat", &status);
if (status != 0) {
    // Call failed -- all outputs are undefined.
    // Get a description if needed:
    // char *msg = C_GetLastErrorString();
    // Do not continue with this model.
    return;
}
// Proceed only on success.
```

The status code is stored in an `int` variable owned by the caller. The API writes into it. If `status != 0`, the call failed. The exact integer value is an error code whose meaning is implementation-defined; the text from `C_GetLastErrorString` is the intended diagnostic.

Importantly, `C_GetLastErrorString` returns a pointer to an internal static buffer. The string is valid only until the next API call. It must be copied if you need to preserve it.

### Python Interface

```python
try:
    model = OrcFxAPI.Model("MyFile.dat")
    model.CalculateStatics()
    line = model["Line1"]
    results = line.TimeHistory("Effective Tension")
except OrcFxAPI.DLLError as e:
    print(f"API call failed: {e}")
```

The Python wrapper checks `lpStatus` after every C call and raises `OrcFxAPI.DLLError` (a subclass of `RuntimeError`) on non-zero status. The exception message is the string from `C_GetLastErrorString`.

### MATLAB Interface

```matlab
try
    model = ofxModel('MyFile.dat');
    model.CalculateStatics();
    line = model('Line1');
    results = line.TimeHistory('Effective Tension');
catch e
    disp(['API call failed: ' e.message]);
end
```

MATLAB similarly converts status codes to errors, thrown as standard MATLAB exceptions with the `C_GetLastErrorString` text.

## Key Parameters & Tradeoffs

- **Manual vs. automatic checking**: The C API gives you full control but requires discipline -- every call site must check the status. The Python/MATLAB wrappers automate the check but the exception must still be caught.
- **Error string lifetime**: In C, `C_GetLastErrorString` returns a transient pointer. For logging, copy it immediately. The Python/MATLAB interfaces handle this automatically by converting to a managed string.
- **Partial failures**: Some operations affect multiple objects. If a batch script or calculation fails partway through, the model may be left in an intermediate state. Always check the model state after a failed calculation.
- **External function errors**: Functions registered as external functions (for user-defined behavior during simulations) have a dedicated error reporting path via `C_RecordExternalFunctionError`. Standard `lpStatus` is not available in that context.

## Limitations & Assumptions

- The API does not provide fine-grained error categories. The status code is an opaque integer; the text string is the only practical means of distinguishing errors programmatically.
- In C, there is no mechanism to query error information without calling `C_GetLastErrorString` -- and that function only reports the most recent error. If multiple errors occur, only the last is retrievable.
- Error codes do not carry structured data (e.g., which parameter was invalid, which file failed to open). The text string may contain such detail but parsing it is fragile.
- Thread safety: `C_GetLastErrorString` returns per-thread error information. Error state from one thread does not affect another.

## Related

- [[../c-api/C_AttachToThread.md|C_AttachToThread]] -- thread affinity management; error checking applies here too
- [[model-building.md]] -- model construction workflow where error checking is critical at each step
- [[thread-safety.md]] -- error state is per-thread, an important thread-safety consideration
- [[../python/Model.md|Model (Python)]] -- Python interface class where errors become exceptions
- [[../matlab/ofxModel.md|ofxModel (MATLAB)]] -- MATLAB interface class with equivalent error handling
