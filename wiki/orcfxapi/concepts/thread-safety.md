---
title: "Thread Safety"
product: "OrcFxAPI"
type: concept
topics: ["thread-safety", "multithreading", "concurrency", "model-affinity"]
source_pages:
  - "orcfxapi/source-summaries/Multithreading.md"
  - "orcfxapi/source-summaries/Typicaluse.md"
  - "orcfxapi/source-summaries/Pythoninterface,Runningmodels.md"
  - "orcfxapi/source-summaries/MATLABinterface,Runningmodels.md"
related_entities:
  - "orcfxapi/c-api/C_AttachToThread.md"
  - "orcfxapi/c-api/C_DetachFromThread.md"
  - "orcfxapi/python/Model.md"
  - "orcfxapi/matlab/ofxModel.md"
related_concepts:
  - "orcfxapi/concepts/error-handling.md"
  - "orcfxapi/concepts/model-building.md"
---
# Thread Safety

## What It Is

The OrcFxAPI DLL is thread safe in the sense that different threads can operate on different OrcaFlex models concurrently. However, each model object has **thread affinity**: all API calls that operate on a particular model, or on any object or handle belonging to that model, must be made from the same thread. When a model is created, it is bound to the creating thread. This binding can be transferred to a different thread using a two-step detachment/attachment protocol, but a model can only ever be bound to one thread at a time.

The thread that owns a model is the only thread permitted to call calculation functions (`C_CalculateStatics`, `C_RunSimulation`, `C_RunSimulation2`), load or save data, extract results, enumerate objects, or modify object data. Violating this rule results in undefined behavior.

## Why It Matters

Multithreaded OrcFxAPI applications are common in two scenarios: (1) batch processing many simulation files in parallel to maximize throughput on multi-core machines, and (2) real-time monitoring systems where a dedicated thread handles model updates and calculations while another thread drives the user interface.

Getting thread affinity wrong is a class of bug that is difficult to diagnose. The API does not detect or report cross-thread violations with error codes -- the behavior is genuinely undefined: crashes, silent data corruption, or deadlocks are all possible. Understanding the model is therefore essential before writing any multithreaded OrcFxAPI code.

## Where It Applies

- **Any multithreaded application** using OrcFxAPI, regardless of language binding
- **Windows GUI applications**: The OrcFxAPI DLL has COM dependencies on Windows. Threads that call into the DLL must have an appropriate COM apartment initialized. The GUI thread of a Windows application is typically a single-threaded apartment (STA). Worker threads must initialize COM appropriately.
- **External functions**: When the OrcaFlex solver invokes a user-registered external function, the solver controls which thread the call occurs on. External functions inherit the solver's thread context and must not themselves attempt to transfer thread affinity.

## How It Works

### The Thread Affinity Model

A model's thread affinity is set when the model is created and applies to every handle derived from it: object handles, result handles, diffraction and fatigue handles. You cannot have one thread operating on a line object while another thread operates on the same model's vessel object -- the entire model tree shares a single affinity.

### Transferring Affinity: The Detach/Attach Protocol

To move a model to a different thread, two steps are required:

1. **Detach**: From the thread that currently owns the model, call `C_DetachFromThread(ModelHandle, &status)`. After this call, the model has no thread affinity. No API calls on this model are valid from any thread until step 2 completes.

2. **Attach**: From the target thread, call `C_AttachToThread(ModelHandle, &status)`. The model is now bound to the calling thread. All subsequent operations must come from this thread.

This protocol is useful in worker-thread patterns: a main thread creates a model, detaches it, signals a worker thread to pick it up, and the worker attaches it.

### Typical Multithreading Pattern

The recommended pattern for parallel processing is one model per thread:

```c
// Thread 1
HANDLE model1 = C_CreateModel(...);
C_LoadSimulation(model1, "File1.sim", &status);
// Extract results from model1...

// Thread 2 (concurrently)
HANDLE model2 = C_CreateModel(...);
C_LoadSimulation(model2, "File2.sim", &status);
// Extract results from model2...
```

No synchronization between the threads is needed because they operate on independent models. Each model has its own memory, its own state, and its own error state.

### Progress Handlers and Threading

Progress handler callbacks (for statics, dynamics, batch processing) are invoked on the same thread that called the calculation function. You can safely access the same model from within the progress handler, and you can call `C_PauseSimulation` or set the cancel flag. However, you must not call `C_DetachFromThread` from within a progress handler.

### External Function Thread Safety

External functions registered with a model execute in the solver's thread context. The solver may use multiple threads internally for computation, but external function callbacks are serialized -- they do not execute concurrently for the same model. The external function must not attempt to transfer the model's thread affinity.

## Key Parameters & Tradeoffs

- **One model per thread vs. thread pool**: The simplest safe approach is to create one model per worker thread and never transfer affinity. This avoids the detach/attach complexity entirely. Use the detach/attach protocol only when the thread that creates a model cannot also be the thread that uses it long-term.
- **COM initialization on Windows**: Worker threads that call OrcFxAPI functions must initialize COM. Use `CoInitializeEx(NULL, COINIT_APARTMENTTHREADED)` for threads that will own models long-term. Failure to initialize COM can cause API calls to fail silently or crash.
- **Number of concurrent models**: The API supports many concurrent models, but practical limits are dictated by memory (each model holds its full data and results) and licence restrictions. The `CreateModelParams` parameter allows specifying a thread count for calculation parallelism within a single model.
- **Python GIL**: In Python, the Global Interpreter Lock (GIL) limits true parallelism. Using `threading.Thread` with separate models still allows concurrent I/O but calculation functions release the GIL internally and can achieve true parallelism.

## Limitations & Assumptions

- **No intra-model parallelism**: You cannot have two threads operating on different objects within the same model. Even read-only operations like result extraction must come from the owning thread.
- **No automatic detection**: The DLL does not validate that calls come from the correct thread. Cross-thread violations go undetected.
- **Detach/Attach is not nestable**: A model can only be detached once before being re-attached. The protocol is a simple two-step handoff, not a reference-counted mechanism.
- **Progress handler restrictions**: You cannot detach a model or destroy it from within a progress handler.

## Related

- [[../c-api/C_AttachToThread.md|C_AttachToThread]] -- function reference for attaching a model to a new thread
- [[../c-api/C_DetachFromThread.md|C_DetachFromThread]] -- function reference for detaching a model from its current thread
- [[error-handling.md]] -- error state is per-thread; each model's error string is independent
- [[model-building.md]] -- model construction considerations in multithreaded contexts
- [[../python/Model.md|Model (Python)]] -- Python Model class, including thread-related behavior
- [[../matlab/ofxModel.md|ofxModel (MATLAB)]] -- MATLAB model class with equivalent threading semantics
