# Wiki Log

## [2026-05-05] init | Wiki initialized
- Created directory structure under `wiki/`
- Wrote CLAUDE.md schema with 6 page type templates, cross-referencing rules, and workflows
- Initialized index.md (catalog shell) and log.md (this file)
- Created subdirectories: orcaflex/{source-summaries,entities,concepts,comparisons}, orcfxapi/{source-summaries,c-api,structs,python,matlab,concepts,external-functions,comparisons}, synthesis/
- Raw sources: 1,017 HTML pages across OrcaFlex (539) and OrcFxAPI (478) in `data/raw/`

## [2026-05-05] classify | Phase 2 — URL-to-category classifier
- Wrote `classify_urls.py` that reads both `url_index.json` files and classifies all 1,017 URLs
- Output: `wiki/.category-map.json` mapping each URL to `{product, url_slug, hash_file, wiki_path, page_type, topic_group}`
- OrcaFlex: all 539 pages → `orcaflex/source-summaries/` (source-summary), with 25+ topic groups
- OrcFxAPI: 268 C_* → `orcfxapi/c-api/` (reference), 99 T* → `orcfxapi/structs/` (reference), 33 Pythonreference,* → `orcfxapi/python/` (reference), 16 MATLABreference,* → `orcfxapi/matlab/` (reference), 32 external-functions, 13 concepts, 17 source-summaries
- Validation: counts match exactly (539 + 478 = 1017)

## [2026-05-05] ingest | Phase 3a Batch — Line entity top-level pages
- Ingested 3 source-summaries for the Line entity: Lines.md (overview), Linedata.md (data form), Lineresults.md (output results)
- Source hashes: 04acb964152cf3770b05efa897d5c95cd8e03925.html, 40bf845b8b6be158dc9546cf3daf2b826c1d214b.html, 8da83d651bebc176bc45af83ec17d27283d424a7.html
- Updated index.md with Lines topic group entries under OrcaFlex > Source Summaries
- Note: 6 other source-summaries exist on disk (Vessels, Vesseldata, 6Dbuoys, 6Dbuoys;Commondata, Turbines, Turbinedata) but were from prior ingestions and not yet listed in index.md

## [2026-05-05] ingest | Phase 3a Batch — Line type foundation pages
- Ingested 12 source-summaries for line type foundation pages:
  - Linetypes,Data.md — Line types data form: view modes, categories (homogeneous pipe, equivalent line, general)
  - Linetypewizard.md — Line type wizard: 3-stage tool for chain, rope/wire, floats, pipe, hose, umbilical
  - Chain.md — Chain properties for studless and studlink: OD, ID, mass/length, stiffness, drag, added mass
  - Chain,Data.md — Chain wizard input data: bar diameter and link type
  - Homogeneouspipe.md — Homogeneous pipe derivation: mass, stiffness, torsional equations from material density, E, nu, OD, t
  - Homogeneouspipe,Data.md — Homogeneous pipe wizard input: material (3 standards + user specified), OD, wall thickness, E, nu
  - Ropewire.md — Rope/wire overview: 5 construction types (Nylon, polyester, polypropylene, 2 wire rope), Marlow Ropes data source
  - Ropewire,Data.md — Rope/wire wizard input: nominal diameter d and construction type
  - Hosesandumbilicals.md — Hoses and umbilicals: 3 hose categories + umbilical, empirical power-law relationships y = a d^b
  - Linewithfloats.md — Line with floats: smeared properties approach, derived vs unaffected properties
  - Linewithfloats,Data.md — Line with floats wizard input: 10 data items (base line type, float geometry, mass, drag, added mass)
  - Covertypes.md — Cover types: resistance scale, normalised resistance, mobilisation scale, downward stiffness, ratcheting length, cover load models (Python)
- Updated index.md with Line Types topic group entries

## [2026-05-05] ingest | Phase 3a Batch — OrcFxAPI general pages
- Ingested 8 new OrcFxAPI source-summaries: Introduction, Overview, Orcina, Python, MATLAB, C++, Delphi, DotNet
- Introduction: OrcFxAPI as DLL, requirements, language recommendations
- Overview: object-oriented model, 5-step API workflow (CreateModel→LoadSimulation→EnumerateObjects→GetTimeHistory→DestroyModel)
- Orcina: company profile and contact details
- Python: brief page pointing to Pythoninterface documentation
- MATLAB: brief page pointing to MATLABinterface documentation
- C++: header file, load-time/run-time linking, DLL location (post-9.6), dependencies (post-11.0), finalisation, experimental OO wrapper
- Delphi: import unit OrcFxAPI.pas, load-time/run-time linking, ExplicitLinkOrcFxAPI conditional
- DotNet: experimental C# P/Invoke interface, NUnit test cases
- Updated index.md with OrcFxAPI Source Summaries section (organised by topic: General, Linking, API Concepts, Model Building, External Functions)
- OrcFxAPI source-summaries now: 18 of 478 total OrcFxAPI pages

## [2026-05-05] ingest | Phase 3a Batch — Python interface pages
- Ingested 6 Python interface source-summaries:
  - Pythoninterface,Introduction.md — Why Python, wrapper advantages, quick example script
  - Pythoninterface,Installation.md — Full installation guide: requirements (Python 3.9-3.14, NumPy, OrcFxAPI), Orcina-supplied embedded Python, python.org installation, virtual environments (venv/virtualenv/Anaconda), embedded vs non-embedded, Python DLL location, importing modules for embedded code, OrcFxAPI module import restrictions (v11.6+ changes), troubleshooting common errors
  - Pythoninterface,Creatingobjects.md — Model creation, accessing built-in/general/environment objects, object access by name, enumerating objects, CreateObject method
  - Pythoninterface,Objectdata.md — Attribute-style data access (data names as Python attrs), boolean data with EnableBooleanDataType policy, 0-based indexed data (InsertRow/DeleteRow/rowCount), general/environment data, show/hide/lock/unlock, wave train selection, post calculation actions, user defined results, current data sets, vessel type data (draught/RAO/direction selection), multibody groups, P-y models, SHEAR7, line contact, code checks, variable data sources, wizards (line type/plasticity/line setup), polar coordinates, object tags, RGB colour (0xBBGGRR convention), fatigue analysis
  - Pythoninterface,Results.md — TimeHistory method, RangeGraph method, Period specification, ObjectExtra helpers, ArclengthRange
  - Pythoninterface,Runningmodels.md — Opening .dat/.sim files, RunSimulation/CalculateStatics, model state, SaveSimulation/SaveData, batch scripts via ProcessBatchScript, progress handlers for statics/dynamics with cancel/pause
- Updated index.md with Python Interface sections (both under API Reference and Source Summaries)
- OrcFxAPI source-summaries now: 28 of 478 total OrcFxAPI pages

## [2026-05-05] ingest | Phase 3a Batch — Python reference: core classes
- Ingested 4 Python reference source-summaries:
  - Pythonreference,Model.md — Model class: construction, ~50+ properties and methods including object management, data load/save (file+memory), simulation execution with autosave, progress handlers (4 types), view rendering (bitmap/metafile), frequency domain results, restart/variation models, thread affinity, spreadsheet/report generation, line setup wizard, batch scripts, post calculation actions, logging control
  - Pythonreference,OrcFxAPImodule.md — Module-level functions: Vector/Vector2 constructors, DLLVersion/DLLLocation, SetLibraryPolicy, FileCreatorVersion/BinaryFileType, OrcaFlex special values (OrcinaDefaultReal, etc.), MoveObjects, CompoundProperties, ExchangeObjects, CalculateMooringStiffness, ReadPanelMesh/SaveWamitGdfPanelMesh (9 panel mesh formats), SolveEquation, GetMultipleTimeHistories, extreme statistics specification/query helpers, direct time series analysis functions, FrequencyDomainMPM, DisableModule, RegisterLicenceNotFoundHandler
  - Pythonreference,OrcaFlexObject.md — Base class: DataNameValid/DataNameRequiresIndex/DataType/VariableDataType, GetData/SetData with attribute syntax, dataChange context manager, data state query/modification (IsDefault, HasChanged, etc.), indexed data row management (GetDataRowCount, InsertDataRow, DeleteDataRow with convenience syntax), object tags (mapping+attribute syntax), AssignWireFrameFromPanelMesh (9 formats), CreateClone, SampleTimes/SampleCount, vars/varDetails, ObjectExtraFieldRequired/RequiredObjectExtraFields, LineResultPoints, UnitsConversionFactor, TimeHistory/StaticResult/TimeHistoryCollated, time history summaries (SpectralDensity, EmpiricalDistribution, RainflowHalfCycles, CycleHistogramBins), AnalyseExtrema, ExtremeStatistics/LinkedStatistics/TimeSeriesStatistics, frequency domain (FrequencyDomainResults, FrequencyDomainMPM, FrequencyDomainResultsProcess), report generation (Summary, AddedMassDamping, Connections, DetailedProperties)
  - Pythonreference,OrcaFlexLineObject.md — Line subclass: lineTypeAt, EulerBucklingLimitExceeded, NodeArclengths, NodeSeabedFrictionTargetPositions, NodePreBendGeometry, SetLayAzimuthFromEndPositions, RangeGraphXaxis, RangeGraph/RangeGraphCollated (with full return value docs), SaveShear7/VIVA file export (16 methods), SaveLineClashingReport
- Updated index.md with Python reference entries
- OrcFxAPI source-summaries now: 28 of 478 total OrcFxAPI pages (Python: 10, C++/Delphi/DotNet: 3, General: 8, API Concepts: 3, Model Building: 5, External Functions: 1)
- 29 Python reference pages remaining to ingest
- Ingested 5 new source-summaries:
  - Vesseldata,Airgap.md — Air gap reporting points for vertical clearance above scaled sea surface
  - Vesseldata,Morisonelements.md — Morison elements rigidly attached to vessel or 6D buoy
  - Vesseldata,Inertiacompensation.md — Superstructure inertia compensation to avoid double-counting
  - Vesseldata,Timehistory.md — Time history vessel motion for primary and superimposed motion
  - Vesseltypes,Structure.md — Vessel type length (Froude scaling), mass/MoI tensor, centre of mass
- Skipped 7 already-existing pages: Vesseltypes.md, Vesseltypes,RAOs.md, Linedata,Endconnections.md, Linedata,Contents.md, Lineresults,Positions.md, 6Dbuoys,Morisonelements.md, 6Dbuoys,Wings.md
- Updated index.md with new sections: Vessel Data, Vessel Types, and entry for Lines > Lineresults,Positions

## [2026-05-05] ingest | Phase 3a Batch — Python reference: subclasses and helpers
- Ingested 6 Python reference source-summaries:
  - Pythonreference,OrcaFlexVesselObject.md — Vessel subclass: AirGap method, PanelPressure method
  - Pythonreference,ObjectExtra.md — ObjectExtra helper for all object types with 18 attributes (support, bending, torsion, drag, stress, fatigue, etc.)
  - Pythonreference,Period.md — Period specification for time history result extraction
  - Pythonreference,ArclengthRange.md — Arc length range specification for range graph results
  - Pythonreference,ViewParameters.md — 3D view rendering parameters: camera, drawing options, highlights, text annotations
  - Pythonreference,ViewFilter.md — View filter to control which model components are drawn
- OrcFxAPI source-summaries now: 34 of 478 total (Python reference: 10 of 33)

## [2026-05-05] ingest | Phase 3a Batch — Python reference: wizard and solver helpers
- Ingested 4 Python reference source-summaries:
  - Pythonreference,MoveObjectPoint.md — Move objects wizard: specifies object and point index
  - Pythonreference,MoveObjectSpecification.md — Move objects spec with 5 helper functions for displacement/rotation types
  - Pythonreference,SolveEquationParameters.md — Optional parameters for SolveEquation numerical solver
  - Pythonreference,PanelPressureParameters.md — Water pressure components for panel pressure calculation
- OrcFxAPI source-summaries now: 38 of 478 total (Python reference: 14 of 33)
- 19 Python reference pages remaining

## [2026-05-05] ingest | Phase 3a Batch — Finishing Python reference (remaining 4 of 33)
- Ingested 4 Python reference source-summaries: AVIFile, BitmapCanvas, Modes, WaveScatter
- AVIFile: video file creation with AddFrame/Close and context manager OpenAVIFile
- BitmapCanvas: multi-snapshot bitmap canvas with Draw/Save/SaveMem/Close, context managers CreateBitmapCanvas/CreateBitmapCanvasClone
- Modes: modal analysis interface, ModalAnalysisSpecification, mode shapes/periods/loads
- WaveScatter: wave scatter analysis, scatterTable data, automation file generation
- Updated index.md: marked Python reference section complete (all 33 pages ingested)
- OrcFxAPI source-summaries now: 57 of 478 total
- Python reference pages: 33 of 33 complete

## [2026-05-05] ingest | Phase 3a Batch — Theory pages (8 foundational pages)
- Ingested 8 theory source-summaries:
  - Linetheory,Structuralmodeldetails.md — Three spring-damper types, five calculation stages
  - Linetheory,Hydrodynamicandaerodynamicloads.md — Drag (standard/Pode/Eames), lift, added mass (constant/variable), slamming
  - Linetheory,Interactionwithseabedandshapes.md — Penetration reaction, damping, friction from seabed/solids
  - Vesseltheory,RAOsandphases.md — Displacement and wave load RAOs, conventions
  - Vesseltheory,Frequencydomain.md — Wave drift load cross-spectra, frequency-dependent added mass/damping, OCIMF linearisation
  - Vesseltheory,Currentandwindloads.md — OCIMF extended method, yaw rate drag
  - Morison'sequation.md — Foundational equation: Froude-Krylov, added mass, drag; trapped water distinction
  - Waves,Cnoidaltheory.md — 5th order cnoidal (Fenton 1990/95), Jacobian elliptic functions
- Updated index.md with Theory section under OrcaFlex Source Summaries
- OrcaFlex source-summaries now: 101 of 539 total
- Theory pages remaining: 57 of 65

## [2026-05-05] ingest | Phase 3a Batch — Line theory calculation stages (5 pages)
- Ingested 5 line theory calculation stage source-summaries:
  - Linetheory,Calculationstage1tensionforces.md — Effective/wall tension, linear/nonlinear/static-dynamic stiffness, Poisson effect
  - Linetheory,Calculationstage2bendmoments.md — Curvature, isotropic/non-isotropic, hysteretic bending
  - Linetheory,Calculationstage3shearforces.md — Shear from bend moment gradient
  - Linetheory,Calculationstage4torsionmoments.md — Twist angle, segment orientation, torsional stiffness
  - Linetheory,Calculationstage5totalload.md — Total load summation
- Updated index.md with calculation stages under Theory
- OrcaFlex source-summaries now: 106 of 539 total
- Theory pages remaining: 52 of 65

## [2026-05-05] ingest | Wave 1 — Parallel theory ingestion (62 pages, 7 agents)
- Launched 6 parallel agents (A1-A6) + 1 catch-up agent for 5 missed pages
- A1 (7 pages): Linepressureeffects, Lineendconditions, Lineendorientation, Linelocalorientation, Treatmentofcompression, Pipestresscalculation, Pipestressmatrix
- A2 (8 pages): Analyticcatenary, Buriedlines, Buriedlineexamples, Clashing, Contentsfloweffects, Dragchains, Seabedtangentialresistance, Interactionwiththeseasurface
- A3 (9 pages): Impulseresponseandconvolution, Inertiacompensation, Manoeuvringload, Otherdamping, RAOqualitychecks, Seastatedisturbance, Timedomainpanelpressure, Vesselrotations, Wavedriftandsumfrequencyloads
- A4 (8 pages): 6Dbuoytheory/Overview, Contactforces, Lumpedbuoyaddedmass/damping/drag, Slamforce, Sparbuoyandtowedfishaddedmassanddamping, Sparbuoyandtowedfishdrag, 3Dbuoytheory, Buoyancyvariationwithdepth
- A5 (8 pages): Currenttheory, Deanstreamfunctiontheory, Frictiontheory, Frictioncoefficientsdata, Rayleighdamping, Rayleighdamping/Guidance, Slammingtheory*, Variableaddedmass*
- A6 (12 pages): Shapetheory, Turbinetheory/Aerodynamicload/Blades/Towerdisturbance, Winchtheory, P-ymodels/Data/Modellingdetails, Seabednonlinearsoilmodeltheory, Variabledata, Variationmodels*, Interpolationmethods*, Extremevaluestatisticstheory*
- Pages marked * were completed by catch-up agent after A5/A6 hit ConnectionRefused errors
- Additional pre-existing theory pages: Linetheory/Overview, Vesseltheory/Framesofreference, Vesseltheory/Stiffnessaddedmassanddamping, Wavetheory, Seabedtheory
- Updated index.md with full Theory section (70 pages across 9 subtopic groups)
- OrcaFlex source-summaries now: 153 of 539 total (28.4%)
- Theory: COMPLETE — all 70 theory pages ingested

## [2026-05-05] ingest | Wave 2 — Parallel UI ingestion (40 pages, 4 agents)
- Launched 4 parallel agents for UI pages
- W2A (11 pages): Editmenu, Calculationmenu, Graphmenu, Helpmenu, Resultsmenu, Replaymenu, Toolsmenu, Viewmenu, Windowmenu, Workspacemenu, Statusbar
- W2B (10 pages): Navigatingin3Dviews, Shadedgraphics, Viewfilters, Viewfilterexamples, Viewparameters, Viewcontrol, Graphs, Modifyinggraphs, Printingcopyingandexportingviews, Howobjectsaredrawn
- W2C (10 pages): Dataforms, Dataformediting, Allobjectsdataform, Comparingdata, Spreadsheets, Textwindows, Selectingobjects, Draggingobjects, Mouseandkeyboardactions, Modelbrowserviews
- W2D (9 pages): Replays, Replaycontrol, Replayparameters, Customreplays, Customreplaywizard, Workspaces, Preferences, Importing3Dmodels, Importingwireframedrawingdata
- W2A agent also backfilled cross-links on Menus.md, Toolbar.md, Filemenu.md, Programwindows.md
- Updated index.md with UI section: Program Windows & Model Browser, Menus, Views & Graphics, Data Forms & Editing, Graphs & Replays, Workspaces & Preferences, Importing & File Operations, Static & Dynamic Analysis
- OrcaFlex source-summaries now: 198 of 539 total (36.7%)
- UI: 47 of 47 UI pages COMPLETE

## [2026-05-05] ingest | Wave 3 — Environment + Line types (77 pages, 6 agents)
- Launched 6 parallel agents: W3A (wave spectra/data, 13p), W3B (wave theory/kinematics, 11p), W3C (seabed/current/scatter, 14p), W3D (chain/ropewire sub-pages, 11p), W3E (hoses/floats sub-pages, 14p), W3F (linetypes core data, 14p)
- W3F had API failure partway — 5 of 14 written; catch-up agent launched for 9 remaining
- Updated index.md with Environment section: Wave Spectra & Data, Wave Theory & Kinematics, Seabed/Current/Sea Data, Wave Scatter Conversion
- Updated index.md with Line Types section: Chain, Rope/Wire, Hoses & Umbilicals, Line with Floats, Linetypes Core Data
- OrcaFlex source-summaries now: 274 of 539 total (50.8%)
- Environment: 41/41 COMPLETE — Line types: 50/51 (1 pending: Structuredata)

## [2026-05-05] ingest | Wave 4 — Model building, Line, Vessel, Results, Statics/Dynamics (107 pages, 6 agents)
- W4A (18 pages): Generaldata sub-pages — Analysis, Drawing, Dynamics, Explicit/Implicit integration, Frequency domain, Jacobians, Logging, Numerical damping, Post calculation actions, Properties report, Reset, Response calculation, Restart state, Results, Statics, User defined results
- W4B (14 pages): Model building — Modellingintroduction, Coordinatesystems, Directionconventions, Datafields, Creatinganddestroyingobjects, Modellingbendrestrictors, Modellingcompressioninflexibles, Modellinglinefeeding, Modellingnonlinearhomogeneouspipes, Modellingspoolpieces, Modellingstressjoints, Modellingvesselslowdrift, Linecontact (Data+Modelling), Objectconnections, Objecttags, Restartanalyses, Transferringparentmodelstateforrestartanalyses
- W4C (23 pages): Line data/results — 12 Linedata sub-pages (Analyticcatenary, Attachments, Feeding, Mid-lineconnections, Pre-bend, Prescribedstartingshape, Propertiesreport, Results, Splinestartingshape, Staticsconvergence, Userspecifiedstartingshape, VIVdrawing), 8 Lineresults sub-pages (Analyticcatenary, Angles, Codechecks, Contact, Contents, Fluidloads, Moments, Motions), Lines,Analyticcatenary, Lines,Analyticcatenarycompatibility, Linesetupwizard
- W4D (19 pages): Vessel data/types — 5 Vesseldata sub-pages (Externallycalculatedprimarymotion, Origindrawing, Propertiesreport, Shadeddrawing, Supports), 12 Vesseltypes sub-pages (CheckingRAOs, Conventions, Currentandwindloads, Drawing, HowtocheckRAOs, Multibodydata, Otherdamping, RAOdatachecklist, SeastatedisturbanceRAOs, Shadeddrawing, Stiffness+addedmass+damping, WavedriftandsumfrequencyQTFs), Vesselmooringstiffnesscalculation, Vesselresponsereports
- W4E (16 pages): Results — Producingresults, Selectingresults, PresentingOrcaFlexresults, TimehistoryandXYgraphs, Rangegraphs, Spectraldensitygraphs, Spectralresponsegraphs, Cyclehistograms, Statistics, Extremevaluestatisticsresults, Linkedstatistics, Instantaneousvaluetables, Staticstatetables, Airgapreport, Lineclashingreport, Timehistorydata
- W4F (17 pages): Statics & dynamics — Buoyandvesselstatics, Linestatics hub + 6 methods (Catenary/Fullstatics/Prescribed/Quick/Spline/Userspecified), Dynamicanalysis hub + 4 sub-pages (Frequencydomain/Quasi-dynamic/Ramping/Timehistorysynthesis), Spectralresponseanalysis, Timedomainfiltering, Timedomainmodels, Useofdiffractionanalysisdata
- Overlap: 4 pages from W4A/B updated existing pages (Generaldata, Generaldata,Logging, Modellingintroduction, Objectconnections, Objecttags)
- OrcaFlex source-summaries now: 386 of 539 total (71.6%)
- Remaining: 153 pages (fatigue, VIV, constraint, automation, post-processing, shape, turbine, 6D-buoy, introduction, files, import, code-checks, attachment, 3D-buoy, link, libraries, modal, objects, winch, general)
- Note: W4A and W4B from a prior session attempt both failed with "Provider request failed" — pages were reassigned in this wave

## [2026-05-05] ingest | Wave 5 — Final OrcaFlex batch (153 pages, 7 agents)
- **ALL 539 ORCAFLEX PAGES NOW COMPLETE (100%)**
- W5A (16 pages): Fatigue analysis — Analysis data, Automation, Commands, Components data, Data, Fatigue points, How damage is calculated, Integration parameters, Introduction, Load cases (rainflow/regular/SHEAR7/spectral), Results (damage/histogram), S-N and T-N curves
- W5B (16 pages): VIV analysis — IwanBlevins, Milan, SHEAR7 + data + modes, VIVA + data + modes + results, VIV analysis/drawing, 2 Vortex tracking models + data/results, Wake oscillator models
- W5C (18 pages): Constraints + Attachments — 6 attachment types (clumps/dragchains/flexjoints/stiffeners + 2 results), 2 drag chain/flex joint results, 1 attachment types overview; 12 constraint sub-pages (Calculated DOFs, Common data, Curvilinear coordinates+examples, Drawing, Externally calculated imposed motion, Imposed motion, Properties report, Results, Solution method, Stiffness and damping)
- W5D (24 pages): Automation + Post-Processing — 2 automation (Batchprocessing, Introduction), 7 batch script (Automating generation, Examples, Handling errors, Introduction, Obtaining data names, Script commands, Script syntax), 3 external/Python (External functions, Python applied loads, Python variable data), 12 post-processing (Basic/Data/Frequency domain/Duplicate/Spectral/Time history/Range graph commands, Instruction format, Instructions wizard, Introduction, OrcaFlex spreadsheet, Pre-defined commands)
- W5E (18 pages): 6D Buoy + Turbine — 9 6D buoy data (Applied loads, Hydrodynamic properties of rectangular box, Lumped buoy drawing+properties, Modelling surface-piercing buoy, Morison elements, Origin drawing, Other uses, Supports), 8 turbine data (BEM and UA, Blade profile, Blades, Drawing, Generator, Hub, Properties report, Tower), Wing type data
- W5F (29 pages): Introduction + Shapes + Code Checks — 9 code checks (API RP 1111, API RP 2RD, API STD 2RD, DNV functional load, DNV OS F201, DNV ST F101, PD 8010, Properties report, main page), 13 introduction (Demonstration version, Distributed OrcaFlex, Installing OrcaFlex, Introduction, OrcaFlex examples, Orcina, Licence monitor, Parallel processing, References and links, Running OrcaFlex, Validation and QA, What's new, Previous versions), 10 shapes (Blocks, Curved plates, Cylinders, Data, Drawing, Labels, Planes, Results, Wire frame, main page)
- W5G (32 pages): Import + Files + Libraries + Modal + Winches + 3D Buoys + Objects + Links + Supports + General — 9 import (AQWA, Generic text files, Hydrostar, MOSES, OrcaWave, RAO table headers, WADAM, WAMIT, main page), 7 files (Data files, Log files, Relative paths, Simulation files, Text data files, Automating generation, Examples), 3 libraries (Building, Using, main page), 2 modal (Data and results, Theory), 6 winches (Control, Data, Drive unit, Results, Wire properties, main page), 4 3D buoys (Data, Properties report, Results, main page), 2 objects (Compound properties report, Morison elements), 3 links (Data, Results, main page), 1 support (Data), 1 general (Move selected objects wizard)
- Updated index.md with all 153 entries under 16 new sections: Getting Started, 6D Buoys, Turbines, Other Objects, Shapes, Attachments, Constraints, Fatigue Analysis, VIV Analysis, Code Checks, Modal Analysis, Importing Hydrodynamic Data, Files & Data Management, Libraries, Automation & Scripting, Post-Processing
- OrcaFlex source-summaries: 539/539 (100%) — OrcFxAPI source-summaries: 57/478 (11.9%) — Total: 596/1017 (58.6%)
- Next: Phase 4 entity synthesis (Line, Vessel, 6DBuoy) and Phase 5 OrcFxAPI ingestion

## [2026-05-05] ingest | Wave 6 — OrcFxAPI complete (421 pages, 7 agents + 1 catch-up)
- **ALL 1,017 PAGES NOW COMPLETE (100%)**
- A1 (76 pages): C API A-F — Analyse*, Assign*, Attach*, AVIFile*, Begin*, Calculate*, Clear*, Close*, Copy*, Create* (17), DataRequires*, Default*, Delete*, Destroy* (14), Detach*, Disable*, Draw*, Enable*, End*, Enumerate*, Exchange*, Execute*, Extend*, External*, Finalise*, Fit*, Force*, Free*
- A2 (106 pages): C API G — Get* (94 data retrieval functions) + Group* (8 hierarchy functions) + 4 General* — 8 pages missed (C_GetWindComponents + 7 Group*); catch-up agent completed them
- A3 (47 pages): C API H-Q (31: Insert*, Invoke*, Load*, LocalExtrema*, Modify*, Module*, Move*, New*, Object*, Open*, Pause*, Perform*, Process*, Query*) + MATLAB reference (16: ofx* functions)
- A4 (55 pages): C API R-Z — Record*, Register*, Reset*, Run*, Save* (28), Set*, Translate*, Use*, View*
- A5 (42 pages): Structs T* A-M — ArclengthRange through Move*
- A6 (57 pages): Structs T* N-Z (41) + Callback types (10: TCalcOptions, TContactFn, TDLLHostFn*, TExtFn*, TFlexJointAxesFn*, TLineAzimuthFn*, TLogFn, TProgressFn, TSetPeriodsFn, TValidateParamFn) + Constants (6: EError, EPeriodType, ESeaDensity, ESpecifiedType, EWaveTheory, TSimulationTimeStatus)
- A7 (38 pages): Source-summaries — Python external functions (16), Native external functions (12), MATLAB interface (7), external stiffness/variable data (3)
- Post-wave cleanup: Moved 33 Python reference pages from `orcfxapi/source-summaries/Pythonreference,*.md` to `orcfxapi/python/*.md` — updated all cross-references and index.md paths
- Updated index.md: C API Functions (268 entries in 18 functional groups), Structs & Types (99 entries in 15 categories), MATLAB Interface (16 entries), External Functions source-summaries (38 entries)
- Final counts: OrcaFlex source-summaries 539/539 (100%) — OrcFxAPI: c-api 268/268, structs 99/99, matlab 16/16, python 33/33, source-summaries 62/62 — Total 1,017/1,017 (100%)
- All source HTML pages now have wiki representation. Ready for Phase 4 entity synthesis.

## [2026-05-05] synthesize | Wave 7 — Big Four entities (4 agents)
- A1: **Line** entity — 3,200+ words, 25 source pages, 15 gotchas. Covers lumped-mass FE model, 8 property categories, 11 result categories, 10 relationships, 8 workflows
- A2: **Vessel** entity — 548 lines, 24 source pages, 12 gotchas. RAO-based motion, QTF/drift, frames of reference, mooring stiffness, all LaTeX equations preserved
- A3: **6DBuoy** entity — 512 lines, 20 source pages, 11 gotchas. Three subtypes (Lumped/Spar/Towed Fish), wing/hydrodynamics, contact, slam
- A4: **LineType** entity — 2,700 words, 22 source pages, 12 gotchas. Seven wizard categories, drag/lift/friction/contact, stress limits, LaTeX equations preserved
- OrcaFlex entities: 4/34 (12%)

## [2026-05-05] synthesize | Wave 8 — Mid-tier entities (5 agents)
- B1: **Constraint** — 12 source pages, calculated DOFs, curvilinear coordinates, imposed motion, solution methods (direct/indirect)
- B2: **Turbine** — 15 source pages, BEM/UA theory, blade/tower/generator, all LaTeX preserved
- B3: **Shape** — 11 source pages, 5 types (block/cylinder/curved plate/plane/wire frame/label)
- B4: **3DBuoy** — 5 source pages, 3-DOF buoy, Morison drag, proportion wet, contact
- B5: **Winch** + **Link** — 10 source pages, winch payout control, spring/damper/tether connection
- OrcaFlex entities: 10/34 (29%)

## [2026-05-05] synthesize | Wave 9 — Sub-type entities (4 agents)
- C1: **VesselType** — 15 source pages, 333 lines, RAOs/QTFs/added mass/damping, 8 property tables
- C2: **SparBuoy** + **TowedFish** + **LumpedBuoy** — 7 source pages, cylinder-based vs abstract geometry
- C3: **Chain** + **Ropewire** + **HoseAndUmbilical** — 22 source pages, wizard-derived properties, empirical formulas
- C4: **Support** + **Wing** + **MorisonElement** — 12 source pages, rigid guides, lift surfaces, Morison cylinders
- OrcaFlex entities: 24/34 (71%)

## [2026-05-05] synthesize | Wave 10 — Attachments + analysis entities (3 agents)
- D1: **DragChain** + **Clump** + **FlexJoint** + **Stiffener** + **BendRestrictor** + **StressJoint** — 10 source pages, all 6 attachment types
- D2: **HomogeneousPipe** + **LineWithFloats** + **CoverType** + **PyModel** — 4 entity pages from ~15 source pages
- D3: **FatigueAnalysis** + **CodeCheck** + **VIVAnalysis** + **ModalAnalysis** — 42 source pages total, 19+13+19+10 gotchas captured
- OrcaFlex entities: 34/34 (100% COMPLETE)

## [2026-05-05] synthesize | Wave 11 — OrcFxAPI entities + concepts (3 agents)
- E1: **Model** + **OrcaFlexObject** entity pages — cross-language (C/Python/MATLAB), 5-state machine, data access patterns
- E2: Core API concepts — **error-handling**, **thread-safety**, **model-building**, **model-states**, **time-history-extraction** (5 pages)
- E3: External function concepts — **external-function-life-cycle**, **python-external-functions**, **native-external-functions**, **external-function-results** (4 pages)
- OrcFxAPI entities: 2/2 (100%) — OrcFxAPI concepts: 9/9 (100%)

## [2026-05-05] synthesize | Phase 5 — Theory concepts + synthesis (4 agents)
- F1: Line theory concepts — **line-structural-model**, **line-pressure-effects**, **line-end-conditions**, **pipe-stress-calculation** (4 pages, ~1,470/1,190/1,320/1,480 words)
- F2: Vessel theory concepts — **vessel-RAOs**, **vessel-impulse-response**, **wave-drift-sum-frequency**, **vessel-frames-of-reference** (4 pages, ~1,200/1,000/1,000/700 words)
- F3: Environment concepts — **wave-theory**, **wave-spectra**, **current-modeling**, **seabed-modeling** (4 pages, 17 source-summaries read)
- G1: Synthesis pages — **orcaflex-vs-api** (10-scenario decision table, 25-row capability comparison), **data-model-mapping** (11 object types mapped across C/Python/MATLAB)
- OrcaFlex concepts: 12/12 (100%) — Synthesis: 2 pages

## [2026-05-05] lint | Phase 6 — First lint pass
- **Link resolution**: ~75 broken links found, all in index.md (referencing not-yet-created concept pages — fixed during index.md update). Entity/concept/source-summary wikilinks: 0 broken.
- **Frontmatter completeness**: ~315 reference files (structs, c-api, matlab) missing `source_pages` — these ARE the primary source, field not applicable. Source-summaries/entities/concepts: 100% complete.
- **Orphan detection**: 1 orphan found (`synthesis/orcaflex-vs-api.md`) — added to index.md. All 34 OrcaFlex entities, 2 OrcFxAPI entities, 12 OrcaFlex concepts, 9 OrcFxAPI concepts well-linked.
- Orphan rate: 0/58 after fix. Overall wiki health: GOOD.

## FINAL COUNTS
| Category | Count |
|----------|-------|
| OrcaFlex source-summaries | 539 |
| OrcFxAPI source-summaries | 62 |
| C API reference pages | 268 |
| Struct/type reference pages | 99 |
| Python reference pages | 33 |
| MATLAB reference pages | 16 |
| OrcaFlex entity pages | 34 |
| OrcFxAPI entity pages | 2 |
| OrcaFlex concept pages | 12 |
| OrcFxAPI concept pages | 9 |
| Synthesis pages | 2 |
| Overview pages | 2 |
| **Total wiki pages** | **1,078** |

All 1,017 HTML sources ingested. 61 synthesized knowledge pages. Wiki ready for use.
