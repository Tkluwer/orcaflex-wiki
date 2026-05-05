---
title: "VIVA"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/VIVA.htm"
toc_path: "VIV analysis|Frequency domain models|VIVA"
source_hash: "19996c4b6076027abc4a82106895c454dcc55cf0.html"
topics: ["VIV", "VIVA", "frequency-domain", "coupling", "energy-balance", "drag-amplification", "modal-analysis"]
entities_referenced: ["Line"]
concepts_referenced: ["VIV", "VIVA", "frequency-domain-VIV", "energy-balance", "coupled-statics", "drag-amplification", "target-mode", "multi-mode-response", "convergence-tolerance", "hydrodynamic-database"]
related_pages: ["VIVAdata.md", "VIVAresults.md", "VIVAmodesfiles.md", "VIVanalysis.md", "SHEAR7.md", "Lineresults,Fluidloads.md"]
last_ingested: "2026-05-05"
---
# VIVA

## Summary
This page describes the OrcaFlex interface to VIVA, a frequency domain VIV prediction program developed by Prof. M Triantafyllou at MIT and distributed by JD Marine (formerly DTCEL). VIVA is licensed separately and uses an energy balance approach to calculate VIV response. The OrcaFlex-VIVA integration involves a coupled, iterative static analysis where VIVA's drag coefficients replace user-specified values. The page covers the calculation procedure, coupling methods (full, partial-automatic, partial-user), mode selection, results output, and the technical details of how OrcaFlex calls the VIVA executable. Orcina was a participating member of the joint industry project that developed this interface.

## Key Content

VIVA is a frequency domain VIV prediction program developed by Prof. M Triantafyllou at MIT and distributed by JD Marine (formerly DTCEL).

> **Note:** VIVA is licensed separately to OrcaFlex. Please contact JD Marine for details.

Orcina was a participating member of a joint industry project, started in 2000 and run by DTCEL and Prof. Triantafyllou of MIT. As part of the project, an interface has been written between OrcaFlex and VIVA. This allows a riser model to be built in OrcaFlex, taking advantage of the usual user interface, and analysed by VIVA (which carries out a frequency domain calculation of VIV response based on an energy balance). Results are reported in spreadsheet form for each single excited mode of vibration. A combined multi-mode response is also reported. Results include amplitudes of vibration, mean effective drag coefficients and fatigue life. The drag coefficients can be used by OrcaFlex to carry out a coupled steady-state VIV analysis.

### OrcaFlex VIVA Interface
The OrcaFlex interface to VIVA has been developed and tested with version 8.4 of VIVA. Please contact JD Marine to obtain a version of VIVA compatible with this version of OrcaFlex.

To use VIVA for VIV analysis of a line, choose VIVA for the line's statics VIV. You must also define further data specific to VIVA on the line data form and on the VIVA data form.

When you perform the OrcaFlex static analysis, VIVA will be run and the drag coefficients calculated by VIVA (for the specified target mode) will be used instead of the user-specified drag coefficients from the line type form. The values of these VIVA drag coefficients, and other results calculated by VIVA, are reported by OrcaFlex.

#### Calculation Procedure
Since the VIVA analysis depends on the position of the line and, vice versa, the position of the line depends on the VIVA analysis, OrcaFlex must perform a coupled, iterative statics calculation as follows:

1. Set the line's drag coefficients to those specified on the OrcaFlex line type form
2. Calculate the static position of the line using those drag coefficients
3. Run VIVA to analyse VIV for that position and update the line drag coefficients to those calculated by VIVA for the specified target mode
4. Recalculate the static position of the line for those new drag coefficients
5. Repeat steps 3 and 4 until the static position has converged

Convergence is achieved when none of the nodes changes position (compared with the previous iteration) by more than $tol \times l$, where $tol$ is the value of **convergence tolerance** and $l$ the length of line represented by that node. Usually only 2 or 3 coupling iterations are required for convergence.

#### VIVA Coupling Method
The choice of **coupling method** determines how the VIVA modes files are handled.

| Method | Description |
|--------|-------------|
| **full** coupling | Generates new modes files at each coupling iteration (i.e. every time VIVA is called) |
| **partial, automatic modes file** coupling | Creates modes files only on the first coupling iteration; this is used in all subsequent coupling iterations |
| **partial, user modes file** coupling | Does not generate modes files, but uses existing ones, specified on the data form, for all coupling iterations |

Full coupling may well be more accurate than partial but, since generating modes files can be time consuming, especially for more complex models, it can be significantly slower.

The partially-coupled approaches are more akin to running VIVA separately. However, the ultimate static solution found by these coupled methods will still differ, because they include the effect of drag enhancement. When running VIVA separately, the only way to account for drag enhancement is to explicitly modify drag coefficients in the OrcaFlex model, which is extremely impractical.

#### First and Last Modes
For full and automatic-partial coupling methods, these values determine which modes are to be included in the modes files and are interpreted in exactly the same way as the analogous SHEAR7 data items. They are not relevant to the partial, user modes file method.

#### Include Coupled Objects
The automatically created modes files are generated by performing a modal analysis. This option determines which degrees of freedom are included in that modal analysis. When left unchecked, only the free degrees of freedom of the line are included; when checked, any coupled degrees of freedom are also included.

#### VIVA Modes Files Directory
The location of the modes files to be passed to VIVA (only relevant to the partial, user modes file coupling method).

The location can be specified as either a relative or a full path. The modes files must be generated separately which is normally done from the modal analysis form.

### Results Output
When OrcaFlex calls VIVA it captures some, but not all, of the resulting output and incorporates it in the OrcaFlex summary results for the line. These output files can also be exported from the VIVA data form or via one of the OrcaFlex automation interfaces using Python, MATLAB, etc.

The output files are automatically exported if you run the static analysis in batch mode or from Distributed OrcaFlex. The files are named using a combination of the OrcaFlex data file name and the line name.

The enhanced drag coefficients can be obtained from a static state range graph of x drag coefficient (or indeed y drag coefficient, which is identical).

### Technical Details
The VIVA interface operates by calling the VIVA executable directly as follows:

1. A temporary folder is created to contain the VIVA input and output files
2. VIVA input files `dyn-n.dat`, `conditions.in`, `risfat.in`, `freq.in`, `modes_us.in` and `curv_us.in` are generated in the temporary folder
3. The last three input files (created according to the coupling method) define the mode frequencies, shapes and curvatures
4. The specified VIVA executable file is copied to the temporary folder
5. The hydrodynamic database files are copied to the temporary directory: `No_Files.in`, `Free.in`, `Forced.in` and all the files specified in `No_Files.in`
6. The VIVA executable is run and the VIVA output files are read by OrcaFlex
7. The output files are parsed by OrcaFlex to find the drag enhancements factors $C\urm{f}$

It is possible to specify a non-standard set of hydrodynamic database files, although doing so is a little convoluted. To do so, make a copy of the VIVA executable in a new folder, and place your non-standard hydrodynamic database files in the same folder. Because OrcaFlex copies hydrodynamic database files from the folder containing the executable file, these hydrodynamic database files will be used.

Note that, if the locations read from the output files do not correspond to the node locations of the line in OrcaFlex, OrcaFlex applies linear interpolation to obtain the corresponding $C\urm{f}$ values. This can occur if the discretisation of the line is non-uniform, or if the VIVA number of points differs from the number of nodes in the OrcaFlex model.

## Cross-References
- [[VIVAdata.md|VIVA data]] -- VIVA-specific data form and properties
- [[VIVAresults.md|VIVA results]] -- VIVA results worksheets and interpretation
- [[VIVAmodesfiles.md|VIVA modes files]] -- generating modes files for VIVA
- [[VIVanalysis.md|VIV analysis]] -- parent topic; choosing VIVA as VIV model
- [[SHEAR7.md|SHEAR7]] -- alternative frequency domain VIV model
- [[Lineresults,Fluidloads.md|Line results: Fluid loads]] -- drag coefficient results
