---
title: "Multithreading"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Multithreading.htm"
toc_path: "Introduction"
source_hash: "122eb28a4e1a0ab724503f2ee74160f8c472fba5.html"
topics: ["multithreading", "thread-safety", "concurrency", "model-affinity"]
entities_referenced: ["C_DetachFromThread", "C_AttachToThread"]
concepts_referenced: ["thread-safety", "model-thread-affinity", "multithreading", "external-function-thread-safety"]
related_pages: []
last_ingested: "2026-05-05"
---
# Multithreading

## Summary
This page describes the thread safety model of the OrcFxAPI DLL. The DLL is thread safe in the sense that different threads can operate on different models concurrently, but each model has affinity to a particular thread. All calls operating on a given model (or its objects) must come from the same thread. The page documents how to transfer a model's thread affinity using `C_DetachFromThread` and `C_AttachToThread`, and notes special implications for external function thread safety.

## Key Content

The OrcFxAPI DLL is thread safe in the sense that different threads can operate on different models concurrently. Models have affinity to a particular thread. That is, all calls to functions which operate on a particular model, or objects within that model, must be made from the same thread. When a model is created it has affinity to the thread in which it is created. A model can be assigned affinity to a different thread by taking the following steps:

1. Call `C_DetachFromThread` from the thread to which the model currently has affinity.
2. Call `C_AttachToThread` from a different thread, after which the model will have affinity to this thread.

There are special implications for external function thread safety.

## Cross-References

- C_DetachFromThread -- referenced but page not yet ingested
- C_AttachToThread -- referenced but page not yet ingested
- Nativeexternalfunctions,Threadsafety -- referenced but page not yet ingested (external function thread safety)
