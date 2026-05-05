---
title: "C++"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C++.htm"
toc_path: "Linking to OrcFxAPI"
source_hash: "71115d1414120f7f2f4b0d9d98f05e2128e92e8a.html"
topics: ["api", "c++", "linking", "dll", "load-time-linking", "run-time-linking"]
entities_referenced: []
concepts_referenced: ["dll-linking", "finalisation", "object-oriented-wrapper"]
related_pages: ["orcfxapi/source-summaries/Delphi.md", "orcfxapi/source-summaries/Introduction.md"]
last_ingested: "2026-05-05"
---
# C++

## Summary
Instructions for linking C++ code to the OrcFxAPI DLL. Coverage includes the required header file (`OrcFxAPI.h`), two linking options (load-time and run-time dynamic linking), DLL location requirements, DLL dependencies (since v11.0), finalisation, and an experimental object-oriented C++ wrapper.

## Key Content

### Header File
To compile C++ code that uses OrcFxAPI, include the header file `OrcFxAPI.h`. This header contains declarations of the DLL's data structures, types, constants and functions.

### Linking Options

**Load-time dynamic linking**: Use the supplied import library `OrcFxAPI.lib`. Pass this import library to the linker during the link stage of your build process.

**Run-time dynamic linking**: Do NOT link the import library. Instead compile and link `OrcFxAPIExplicitLink.c`. You must load the DLL yourself, typically via `LoadLibrary`. Before calling any OrcFxAPI functions, call `InitializeOrcFxAPI` passing the module handle of the OrcFxAPI DLL.

Special linking requirements apply for external function DLLs (see Nativeexternalfunctions page).

### OrcFxAPI DLL Location
When using load-time dynamic linking, the loader uses the Windows DLL search order. Older versions of OrcaFlex installed the DLL to the Windows system directory. Starting with OrcaFlex 9.6, the DLL is installed under the OrcaFlex installation directory in `OrcFxAPI\Win32` (32-bit) and `OrcFxAPI\Win64` (64-bit).

The recommended way to ensure the DLL is found is to place it in the same directory as your program's executable file.

For run-time dynamic linking, you are responsible for specifying the DLL location — either rely on the DLL search order by passing `"OrcFxAPI.dll"` to `LoadLibrary`, or specify the full path.

### OrcFxAPI DLL Dependencies (since v11.0)
Starting with version 11.0, the OrcFxAPI DLL's dependencies must be located alongside the DLL. These are packaged as a Windows assembly in `OrcFxAPI\Win32\lib32` and `OrcFxAPI\Win64\lib64`. If you copy the DLL away from its installation directory, you must also copy the appropriate dependencies (`lib32` or `lib64` depending on bitness).

### Finalisation
If the OrcFxAPI DLL is unloaded other than during process termination, call `C_FinaliseLibrary` immediately before the DLL is unloaded. Do NOT call `C_FinaliseLibrary` while inside a `DllMain` function.

### Object Oriented Interface (Experimental)
An experimental, unsupported C++ object-oriented wrapper is provided as source code (`OrcFxAPI_wrapper.h` and `OrcFxAPI_wrapper.cpp`). It sits on top of `OrcFxAPI.h` and requires C++11. This wrapper only supports Unicode text.

Key caveats:
- Purely experimental and supplied on an unsupported, as-is basis
- Not documented, though very similar to the Python and MATLAB interfaces
- Incomplete — not all OrcFxAPI functionality is implemented
- May be useful in some circumstances despite these provisos
