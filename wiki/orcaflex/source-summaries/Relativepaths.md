---
title: "Relative paths"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Relativepaths.htm"
toc_path: "User interface|OrcaFlex files"
source_hash: "06c97369cebea69708befd9bc7d99c58b3ac2f86.html"
topics: [files, paths, relative paths, file references, parent file, working directory]
entities_referenced: []
concepts_referenced: [relative paths, parent file, working directory, file name resolution]
related_pages: ["Datafiles.md", "Simulationfiles.md", "Textdatafiles.md"]
last_ingested: "2026-05-05"
---
# Relative paths

## Summary
This page defines how OrcaFlex resolves relative file paths. It explains the concept of a "parent file" (the file containing the reference) and lists the specific parent file for every context in which relative paths are used across OrcaFlex. When the parent file is undefined, OrcaFlex falls back to the Windows working directory at the time OrcaFlex was started.

## Key Content

### Definitions
- A **full path** fully and uniquely defines the file's location, e.g. `C:\My Documents\Temp.dat`.
- A **relative** path omits the leading drive and (optionally) some or all directories preceding the file name, e.g. `Temp.dat` or `Project1\Temp.dat`.

### Parent File Determination
A relative path is taken to be relative to the directory containing the *parent file*. How this parent is defined depends on context:

1. For file names in **OrcaFlex spreadsheets**, the parent file is the spreadsheet file.
2. For file names in **batch script files**, the parent file is the batch script file.
3. For file names used by the **custom replay wizard**, the parent file is the custom replay file.
4. For **time history file names, external function file names, external tabular current data, external full field wind files, external tabular contents data, post calculation action scripts, user defined results scripts, SHEAR7 file names, VIVA file names, and imported 3D models for shaded graphics**, the parent file is the latest file (`.dat`, `.yml` or `.sim`) that you have opened or saved to.
5. For **load case file names in a fatigue analysis**, the parent file is the latest `.ftg` file that you have opened or saved to.
6. For **functional load case file names** in an OrcaFlex model, the parent file is the OrcaFlex model file.
7. For file names in a **text data file**, the parent file is the text data file.
8. For file names in a **list of batch files**, the parent file is the list file.

### Fallback
If the parent file is undefined (such as with a new model or fatigue analysis which has not yet been saved), OrcaFlex uses the Windows working directory when OrcaFlex was started. In all other cases OrcaFlex uses the working directory.

### Rationale
Relative paths are usually more convenient than full paths. For example, if all files referred to in a batch script are placed in (or below) the same directory as that script file, using relative paths means the script will still work if you rename the directory or copy it to another location.

## Cross-References
- Post-processing,OrcaFlexspreadsheet.htm -- OrcaFlex spreadsheet
- Batchscript,Introduction.htm -- batch script files
- Customreplaywizard.htm -- custom replay wizard
- Timehistorydata.htm -- time history files
- Externalfunctions.htm -- external functions
- Fatigueanalysis,Introduction.htm -- fatigue analysis
- Codechecks,DNVfunctionalload.htm -- functional load case files
- [[Textdatafiles.md|Text data files]]
- Automation,Batchprocessing.htm -- batch processing list files
