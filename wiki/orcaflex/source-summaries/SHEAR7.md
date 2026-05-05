---
title: "SHEAR7"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/SHEAR7.htm"
toc_path: "VIV analysis|Frequency domain models|SHEAR7"
source_hash: "5b91e5ed233cbc914e2a251f99093c31bb405ba9.html"
topics: ["VIV", "SHEAR7", "frequency-domain", "coupling", "drag-amplification", "modal-analysis", "modes-file"]
entities_referenced: ["Line"]
concepts_referenced: ["VIV", "SHEAR7", "frequency-domain-VIV", "coupled-statics", "drag-amplification", "convergence-tolerance", "modal-analysis", "modes-file", "Strouhal-number", "stick-slip-hysteresis", "SHEAR7-coupling-method"]
related_pages: ["SHEAR7datafile.md", "SHEAR7modesfile.md", "VIVanalysis.md", "Linedata.md", "Lineresults,Fluidloads.md", "Modalanalysis,Dataandresults.md", "Batchscript,Scriptcommands.md", "VIVA.md"]
last_ingested: "2026-05-05"
---
# SHEAR7

## Summary
This page describes the OrcaFlex interface to SHEAR7, a frequency domain VIV prediction program developed by Prof. K Vandiver at MIT and distributed by AMOG. SHEAR7 is licensed separately from OrcaFlex. The OrcaFlex-SHEAR7 integration is built around OrcaFlex's ability to export SHEAR7 data files and modes files, and to run SHEAR7 directly within a coupled, iterative static analysis. The coupling iteration updates drag coefficients calculated by SHEAR7 until the static position converges, typically in 2-3 iterations. The page documents the coupling methods, mode selection, file handling, and technical details of the SHEAR7 executable interface.

## Key Content

SHEAR7 is a frequency domain VIV prediction program developed by Prof. K Vandiver at MIT and distributed by AMOG. The link to SHEAR7 is based around OrcaFlex's ability to export SHEAR7 data files and SHEAR7 modes files.

> **Note:** SHEAR7 is licensed separately to OrcaFlex. Please contact AMOG for details.

### OrcaFlex SHEAR7 Interface
To use SHEAR7 for VIV analysis of a line, choose SHEAR7 for the line's statics VIV. You must also define further data specific to SHEAR7 on the line data form and on the SHEAR7 data form.

When you perform the OrcaFlex static analysis, SHEAR7 will be run, and the drag coefficients calculated by SHEAR7 will be used by OrcaFlex instead of the user-specified drag coefficients from the line type form. The values of these SHEAR7 drag coefficients, and other results calculated by SHEAR7, are reported by OrcaFlex.

#### SHEAR7 Executable File Location, SHEAR7 Lift File Location
In order for OrcaFlex to run SHEAR7, the location of the SHEAR7 executable file must be defined. In addition, SHEAR7 requires a file to specify lift coefficients, usually named `common.cl`. Typically the lift file will be the standard one supplied with SHEAR7.

Both of these file locations are given (either as relative or full paths) on the SHEAR7 data form. The location of the executable file must be given explicitly. The lift file location may be left blank, in which case OrcaFlex will look for a file named `common.cl` in the same folder as the executable file.

#### SHEAR7 Coupling Method
Since the SHEAR7 analysis depends on the position of the line and, vice versa, the position of the line depends on the SHEAR7 analysis, OrcaFlex must perform a coupled, iterative statics calculation as follows:

1. Set the line's drag coefficients to those specified on the OrcaFlex line type form
2. Calculate the static position of the line using those drag coefficients
3. Run SHEAR7 to analyse VIV for that position and update the line drag coefficients
4. Recalculate the static position of the line for those new drag coefficients
5. Repeat steps 3 and 4 until the static position has converged

Convergence is achieved when none of the nodes changes position (compared with the previous iteration) by more than $tol \times l$, where $tol$ is the value of **convergence tolerance** and $l$ the length of line represented by that node. Usually only 2 or 3 coupling iterations are required for convergence.

The choice of **coupling method** determines how the coupling iterations and the SHEAR7 modes file are handled:

| Method | Description |
|--------|-------------|
| **full** coupling | Generates a new modes file at each coupling iteration (i.e. every time SHEAR7 is called) |
| **partial, automatic modes file** coupling | Creates a modes file only on the first coupling iteration; this is used in all subsequent coupling iterations |
| **partial, user modes file** coupling | Does not generate a modes file, but uses an existing one, specified on the data form, for all coupling iterations |
| **user specified drag amplification** | Does not perform coupling iterations, but instead uses drag amplification factors read from a SHEAR7 `.plt` file |

Full coupling may well be more accurate than partial but, since generating a modes file can be time consuming, especially for more complex models, it can be significantly slower.

The partially coupled approaches are more akin to running SHEAR7 separately. However, the ultimate static solution found by these coupled methods will still differ, because they include the effect of drag enhancement.

When running SHEAR7 separately from OrcaFlex, you can account for drag enhancement using user specified drag amplification. The drag amplification factors are read from a SHEAR7 `.plt` file which would typically be generated by your separate SHEAR7 analyses.

#### First and Last Modes
For full and automatic-partial coupling methods, these values determine which modes are to be included in the modes file. They are not relevant to the partial, user modes file method.

A value of ~ for **first mode** is interpreted as the *lowest*-numbered transverse or inline mode; similarly, ~ for **last mode** means the *highest*-numbered such mode. OrcaFlex modal analysis classifies modes as either transverse and mostly transverse or inline and mostly inline. The choice of which set of modes, transverse or inline, to output to the automatically-generated modes file is determined by the selected response on the SHEAR7 data form. (This choice is not available for earlier SHEAR7 versions, for which transverse and mostly transverse modes are output.)

The SHEAR7MdsFile batch script command applies the same interpretation to the FirstMode and LastMode parameters.

#### Include Coupled Objects
The automatically created modes file is generated by performing a modal analysis. This option determines which degrees of freedom are included in that modal analysis. When left unchecked, only the free degrees of freedom of the line are included; when checked, any coupled degrees of freedom are also included.

#### SHEAR7 Modes File Name
The name of the modes file to be passed to SHEAR7 when using the partial, user modes file coupling method. This may be given as either a relative or a full path. The modes file must be generated separately, which is normally done either from the modal analysis form or using batch script.

#### SHEAR7 `.plt` File Name
The name of the `.plt` file to be passed to SHEAR7 when using user specified drag amplification. This may be given as either a relative or a full path. The plt file must be generated separately, typically by running SHEAR7; either external to OrcaFlex, or through the OrcaFlex SHEAR7 interface.

### Results Output
When OrcaFlex calls SHEAR7 it captures the resulting output files and incorporates them in the OrcaFlex summary results for the line. These output files can also be exported, from the SHEAR7 data form or by using the SHEAR7OutputFile batch script command.

The output files are automatically exported if you run the static analysis in batch mode or from Distributed OrcaFlex. The files are named using a combination of the OrcaFlex data file name and the line name.

The enhanced drag coefficients can be obtained from a static state range graph of x drag coefficient (or indeed y drag coefficient which is identical).

### Technical Details
The SHEAR7 interface operates by calling the SHEAR7 executable directly as follows:

1. A temporary folder is created to contain the SHEAR7 input and output files
2. A SHEAR7 `.dat` file is generated in the temporary folder
3. The SHEAR7 modes file is created (according to the coupling method) in the temporary folder and named `common.mds`
4. The specified lift file is copied to the temporary folder and renamed `common.cl`
5. If stick-slip hysteresis is modelled then a `common.cat` file and an `.inhyst` file are generated in the temporary folder
6. The SHEAR7 executable is run, and the SHEAR7 output files are read by OrcaFlex
7. The `.plt` file is parsed by OrcaFlex to find the drag enhancements factors $C\urm{f}$

This process depends heavily on the current implementation details of SHEAR7. Orcina has developed and tested the SHEAR7 interface with the SHEAR7 versions listed on the SHEAR7 data form, but cannot guarantee that other versions of SHEAR7 will be compatible with the SHEAR7 interface.

**Notes:**

| Note |
|------|
| If the locations read from the `.plt` file do not correspond to the node locations of the line in OrcaFlex, OrcaFlex applies linear interpolation to obtain the corresponding $C\urm{f}$ values. This can occur if the discretisation of a user-supplied modes file differs from that of the OrcaFlex line. |
| When the partial, user modes file coupling method is used, the interface to SHEAR7 will still name the copy of the specified modes file as `common.mds`, and the SHEAR7 `.dat` file will use calculation mode 2. The temporary `common.mds` file that is used by SHEAR7 is a copy of the user-specified modes file, even though it has the default modes file name. |
| For SHEAR7 4.11 and later, all file extensions are prefixed with `s7`. So `.dat` becomes `.s7dat`, `.mds` becomes `.s7mds`, etc. |

## Cross-References
- [[SHEAR7datafile.md|SHEAR7 data file]] -- data form and export settings for SHEAR7
- [[SHEAR7modesfile.md|SHEAR7 modes file]] -- generating and selecting modes for SHEAR7
- [[VIVanalysis.md|VIV analysis]] -- parent topic; choosing SHEAR7 as VIV model
- [[Linedata.md|Line data]] -- line data form with VIV page
- [[Lineresults,Fluidloads.md|Line results: Fluid loads]] -- drag coefficient results
- [[Modalanalysis,Dataandresults.md|Modal analysis]] -- generating modes for SHEAR7
- [[Batchscript,Scriptcommands.md|Batch script commands]] -- SHEAR7MdsFile and SHEAR7OutputFile commands
- [[VIVA.md|VIVA]] -- alternative frequency domain VIV model
