---
title: "What's new in this version"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/What'snewinthisversion.htm"
toc_path: "Introduction"
source_hash: "a38e7590dc8bc73254fc230226459f8bb73c6cc1.html"
topics: [version history, release notes, 11.6, new features, bug fixes, shaded graphics, frequency domain, lines, constraints, variable data, fatigue, user interface, OrcFxAPI]
entities_referenced: [Line, Vessel, 6D Buoy, Turbine, Constraint, Shape, Line Type]
concepts_referenced: [shaded graphics, DirectX 12, physically based rendering, frequency domain, view filters, line setup wizard, variable data, Python, YAML, fatigue analysis, OrcFxAPI, workspace, custom replays, panel mesh, external file references]
related_pages: [Whatwasnewinpreviousversions.md, Shadedgraphics.md, Linesetupwizard.md, Viewfilters.md, Workspaces.md, Parallelprocessing.md]
last_ingested: "2026-05-05"
---
# What's new in this version

## Summary
Documents all changes in OrcaFlex version 11.6, covering sub-versions 11.6a, 11.6b, and 11.6c. Major features include a complete re-implementation of shaded graphics using DirectX 12 with physically based rendering, new frequency domain capabilities, view filters for per-view drawing customisation, YAML format for workspaces and custom replays, generalised line setup wizard, and numerous OrcFxAPI extensions.

## Key Content

**Warning:** When opening existing model files prepared by older versions, beware of compatibility issues. Binary data files have strong version compatibility features, but text data files do not. Use the binary data file format to transfer models between different program versions. When performing restart analyses, beware of compatibility issues if the parent model was run in a different version. The best practice is to run both parent and child models in the latest available version.

### New in Version 11.6c

#### Line Setup Wizard
The line setup wizard has exposed a new convergence parameter named **delta**. This determines the size of perturbation when calculating the Jacobian by perturbation. This value should be chosen to be larger than the statics convergence tolerance. In previous versions this value existed, but was hard-coded to be 1e-8 which for some models is too small. When loading models initially created in older versions, this value of 1e-8 is preserved, and you may need to increase it to, for example, the new default value of 1e-4.

#### Shaded Graphics
The shaded sea surface now only resamples the sea surface $Z$ when necessary. This should increase performance navigating the shaded model when the simulation is not running or replaying.

#### Bug Fixes (11.6c)
12 bugs fixed including: line setup wizard failures near profiled sections, restart analysis errors with released mid-line connections, default workspace application on command-line startup, seabed grid alignment, sky pixels visible underwater, Z-fighting of sea surface co-planar polygons, frequency domain replay errors with shapes, unit validation for user defined results, unresponsiveness with simultaneous profile graphs, library model crashes, turbine blade colour inconsistencies, and mooring stiffness matrix errors for indirectly connected vessels.

### New in Version 11.6b

#### User Interface
- Name labels and label shapes are now drawn in shaded graphics views
- Each object can now specify its name label colour (previously always the object colour)
- Maximum number of samples per pixel in multi-sample anti-aliasing can now be specified for shaded views

#### Bug Fixes (11.6b)
7 bugs fixed including: 3D model import failures, empty view parameter controls, UDR evaluation for constraints in frequency domain, shadow rendering issues underwater, UDR units validation, boolean cell grid control crashes, and shaded projection mode API accessibility.

### New in Version 11.6a

#### Shaded Graphics
- Re-implemented using DirectX 12 with physically based rendering (PBR)
- Sea surface, seabed, and sky drawn with advanced lighting models and greater customisation
- Shadows cast by objects according to sun position
- Underwater POV simulates natural absorption and scattering of light
- New view parameter projection mode: perspective or parallel
- 3D model import re-implemented using Open Asset Importer Library (Assimp), with improved .obj fidelity

#### Frequency Domain
- Results can now be reported for either wave frequency solve or low frequency solve
- Vessels can now be connected as child objects
- Sea state disturbance RAOs supported with corresponding environmental results
- Vessel other damping force and moment results available
- Line drag force results available
- Morison element drag force results for buoys and vessels

#### Lines
- Radial position can now be directly specified for stress component results (replaces inner/outer/mid-wall)
- Line segment pen can now optionally be specified by line section
- New horizontal end force result (magnitude of GX+GY end forces)
- Line properties report now allows reference contents density specification
- Seabed span summary now reports maximum curvature and minimum bend radius
- Minimum bend radius variable data sources can now be modified after calculation

#### Constraints
- Stiffness and damping loads can now be specified in terms of full 6x6 matrices
- Stiffness and damping loads can be specified via Python variable data

#### Applied Loads
- Applied loads can now be specified via Python variable data

#### Variable Data
- Time history variable data sources can now be specified in an external file

#### Wire Frame Data
- Wire frame drawing data for vessels, vessel types, lumped 6D buoys and wire frame shapes can now be specified by an external panel mesh file, reducing file storage and removing vertex/panel limits

#### Environment
- 3D seabed data can now be specified in an external file
- Nominal depth for wave theory and current vertical stretching can now be directly specified

#### Line Setup Wizard
- Generalised to allow arbitrary line results variables (including user defined results) as targets

#### Move Selected Objects Wizard
- Can now rotate objects around an arbitrary axis (previously only horizontal plane rotation)

#### Compound Object Properties
- Report now includes wetted volume and centre of wetted volume

#### Turbines
- Turbine frame axes now drawn instead of hub frame axes when drawing local axes
- Bladed-style turbine controller DLL wrapper examples updated for north direction data change

#### Fatigue Analysis
- Rainflow damage rate sample duration calculation changed from time between first/last extrema to total sample duration ($T_\textrm{to} - T_\textrm{from}$)

#### User Interface
- View filters for per-view customisation of drawing properties using regex pattern matching
- Broken external file reference repair dialog extended to all file types
- Row reordering in tables via ALT + arrow keys
- Improved auto suggest features, now in grid controls and relative path aware
- New references report (Model | Show references report)
- Workspaces now saved in YAML format (`.wrk` extension preserved)
- Custom replays now saved in YAML format (`.txt` extension preserved)
- All objects data form now presents stacked 6D buoy data
- Model browser can sort selected objects by name
- New preference to display full file name in window caption
- New menu item: File | Copy to clipboard

#### External Function Examples
- Integrated into OrcFxAPI documentation (Python and Native C++ examples)
- Native examples rewritten in C++ for simpler code

#### OrcFxAPI
- Python 3.9+ support (older versions no longer supported)
- Importing OrcFxAPI module permitted in embedded Python code in certain scenarios
- C_UseCalculatedPositionsForStatics extended to allow simulation time specification
- New functions C_SavePanelMesh and C_SavePanelMeshMem for creating WAMIT GDF files
- Connections report exportable via C_SaveSpreadsheet
- Model view output functions can replicate show trails feature
- New function C_CreateBitmapCanvasClone for efficient multi-image production
- Browser group expanded state settable via API

#### Bug Fix (11.6a)
- Solve coupled systems line statics step 2 option could cause stack overflow for large models

## Cross-References
- [[Whatwasnewinpreviousversions.md|What was new in previous versions]] -- changes from 7.0 through 11.5
- [[RunningOrcaFlex.md|Running OrcaFlex]] -- command line parameters
- [[Parallelprocessing.md|Parallel processing]] -- thread count
- Shaded graphics, view filters, workspaces, and line setup wizard pages (linked from above)
