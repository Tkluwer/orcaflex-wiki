---
title: "Delphi"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Delphi.htm"
toc_path: "Linking to OrcFxAPI"
source_hash: "6cdfa59bbfc43480f2758c6cad88b7e0f439a81f.html"
topics: ["api", "delphi", "linking", "dll", "load-time-linking", "run-time-linking"]
entities_referenced: []
concepts_referenced: ["dll-linking", "finalisation"]
related_pages: ["orcfxapi/source-summaries/C++.md", "orcfxapi/source-summaries/Introduction.md"]
last_ingested: "2026-05-05"
---
# Delphi

## Summary
Instructions for linking Delphi code to the OrcFxAPI DLL. Uses the import unit `OrcFxAPI.pas` which contains declarations of all DLL data structures, types, constants, and functions. Two linking modes are available: load-time dynamic linking (default) and run-time dynamic linking.

## Key Content

### Import Unit
To link to OrcFxAPI using Delphi, use the import unit `OrcFxAPI.pas`. This unit contains declarations of the DLL's data structures, types, constants and functions.

### Linking Options

**Load-time dynamic linking (default)**: Using `OrcFxAPI.pas` will lead to your application linking to the DLL by load-time dynamic linking.

**Run-time dynamic linking**: Define the conditional `ExplicitLinkOrcFxAPI`. You must load the DLL yourself, typically via `LoadLibrary`. Before calling any OrcFxAPI functions, call `InitializeOrcFxAPI` passing the module handle of the OrcFxAPI DLL.

Special linking requirements apply for external function DLLs (see Nativeexternalfunctions page).

### OrcFxAPI DLL Location
When using load-time dynamic linking, the loader uses the Windows DLL search order. Older versions of OrcaFlex installed the DLL to the Windows system directory. Starting with OrcaFlex 9.6, the DLL is installed under the OrcaFlex installation directory in `OrcFxAPI\Win32` (32-bit) and `OrcFxAPI\Win64` (64-bit).

The recommended way to ensure the DLL is found is to place it in the same directory as your program's executable file.

For run-time dynamic linking, you are responsible for specifying the DLL location — either rely on the DLL search order by passing `'OrcFxAPI.dll'` to `LoadLibrary`, or specify the full path.

### OrcFxAPI DLL Dependencies (since v11.0)
Starting with version 11.0, the OrcFxAPI DLL's dependencies must be located alongside the DLL. These are packaged as a Windows assembly in `OrcFxAPI\Win32\lib32` and `OrcFxAPI\Win64\lib64`. If you copy the DLL away from its installation directory, you must also copy the appropriate dependencies (`lib32` or `lib64` depending on bitness).

### Finalisation
If the OrcFxAPI DLL is unloaded other than during process termination, call `C_FinaliseLibrary` immediately before the DLL is unloaded. Do NOT call `C_FinaliseLibrary` while inside a `DllMain` function.
