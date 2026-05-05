---
title: "Log files"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Logfiles.htm"
toc_path: "User interface|OrcaFlex files"
source_hash: "05e5200ca7f7833cbfbe8e9f78b63a119439c162.html"
topics: [files, log files, simulation, results, temporary files, registry]
entities_referenced: []
concepts_referenced: [log files, simulation file storage, temporary directory, registry configuration, environment variables]
related_pages: ["Simulationfiles.md"]
last_ingested: "2026-05-05"
---
# Log files

## Summary
This page explains how OrcaFlex stores simulation results internally via log files. Log files are temporary files used during and after simulation; they are never directly accessed by users. The page documents how the log file storage location is determined -- through a priority chain of registry settings, environment variables, and the Windows temporary directory -- and how users can customize the location when the default temporary drive has insufficient space.

## Key Content

### Overview
OrcaFlex stores the results of a simulation by sampling at regular intervals and storing the samples in a temporary log file. When you save the simulation, OrcaFlex writes the data to the simulation file, followed by a copy of the log file, so that sampled values can be read back later. Log files are used internally by OrcaFlex and are never used directly by the user.

### Log File Location
By default, log files are stored in the user's temporary directory. However, the temporary directory may be located on a drive without sufficient free space. The location can be modified through the registry. The location is determined by checking the following values in order, using the first one found:

1. **Per-user registry setting**
   - Key: `HKEY_CURRENT_USER\SOFTWARE\Orcina\OrcaFlex`
   - Name: `Log file location`
   - Type: `REG_SZ`

2. **Machine-wide registry setting**
   - Key: `HKEY_LOCAL_MACHINE\SOFTWARE\Wow6432Node\Orcina\OrcaFlex` (64-bit OS)
   - On a 32-bit OS: `HKEY_LOCAL_MACHINE\SOFTWARE\Orcina\OrcaFlex`
   - Name: `Log file location`
   - Type: `REG_SZ`

3. **The user's temporary directory**, as returned by the Windows `GetTempPath` function.

If you do need to specify the log file location, use the machine-wide registry setting if possible, because this will apply to all users.

The user's temporary directory is determined by checking environment variables, using the first path found: first `TMP`, then `TEMP`. A simple way to customise the log file location without modifying the registry is to create a batch command file that sets the environment variables and then starts OrcaFlex:

```
set TMP=path\to\temp\directory
set TEMP=%TMP%
start OrcaFlex
```

## Cross-References
- [[Simulationfiles.md|Simulation files]] -- how simulation files include log file data
