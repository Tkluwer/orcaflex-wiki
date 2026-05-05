---
title: ".net"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/DotNet.htm"
toc_path: "Linking to OrcFxAPI"
source_hash: "a1aef6d90c52c63316ef4b0adec4387786ba3448.html"
topics: ["api", ".net", "c#", "linking", "experimental"]
entities_referenced: []
concepts_referenced: ["p/invoke", "experimental-interface"]
related_pages: ["orcfxapi/source-summaries/C++.md", "orcfxapi/source-summaries/Python.md", "orcfxapi/source-summaries/MATLAB.md"]
last_ingested: "2026-05-05"
---
# .net

## Summary
An experimental, unsupported interface between OrcFxAPI and .NET languages. It is supplied as a C# source file (`OrcFxAPI.cs`) that links to the OrcFxAPI native DLL using P/Invoke. The interface is incomplete but may be useful to experienced .NET programmers. NUnit test cases are provided as examples.

## Key Content

### Interface Availability
An experimental, unsupported interface between OrcFxAPI and .NET languages is provided. It is supplied as a C# source code file that links to the OrcFxAPI native DLL using P/Invoke.

### Usage

**For C# projects**: Simply add the source file `OrcFxAPI.cs` to the project.

**For other .NET languages**: Create a C# class library from `OrcFxAPI.cs`, then reference that class library.

### Caveats
- Purely experimental and supplied on an unsupported, as-is basis
- Not documented, although it is very similar to the Python and MATLAB interfaces
- A set of NUnit test cases is supplied that serve as useful examples
- Incomplete — not all functionality of OrcFxAPI has been implemented
- May be useful to experienced .NET programmers despite these provisos
