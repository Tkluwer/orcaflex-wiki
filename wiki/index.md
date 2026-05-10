# OrcaFlex Knowledge Base Index

## OrcaFlex — Product Documentation

### Overview
- [[orcaflex/_overview.md|OrcaFlex Overview]] — What OrcaFlex is, what it models, navigation hub

### Getting Started
- [[orcaflex/source-summaries/Introduction.md|Introduction]] — OrcaFlex overview: what it models, key features, analysis capabilities
- [[orcaflex/source-summaries/InstallingOrcaFlex.md|Installing OrcaFlex]] — System requirements, installation procedure, Sentinel RMS licence system
- [[orcaflex/source-summaries/RunningOrcaFlex.md|Running OrcaFlex]] — Starting OrcaFlex, command line options, splash screen
- [[orcaflex/source-summaries/Demonstrationversion.md|Demonstration version]] — Limitations of the free demonstration version
- [[orcaflex/source-summaries/DistributedOrcaFlex.md|Distributed OrcaFlex]] — Distributed processing for batch and fatigue analyses across multiple machines
- [[orcaflex/source-summaries/Parallelprocessing.md|Parallel processing]] — Multi-core parallel processing configuration and guidelines
- [[orcaflex/source-summaries/Orcina.md|Orcina]] — Orcina company and contact information
- [[orcaflex/source-summaries/Orcinalicencemonitor.md|Orcina licence monitor]] — Licence monitor tool for viewing/managing licence usage
- [[orcaflex/source-summaries/OrcaFlexexamples.md|OrcaFlex examples]] — Example files and models included with OrcaFlex
- [[orcaflex/source-summaries/ValidationandQA.md|Validation and QA]] — Quality assurance and validation processes
- [[orcaflex/source-summaries/What'snewinthisversion.md|What's new in this version]] — New features and changes in the current version
- [[orcaflex/source-summaries/Whatwasnewinpreviousversions.md|What was new in previous versions]] — Historical release notes for previous versions
- [[orcaflex/source-summaries/Referencesandlinks.md|References and links]] — External references, standards, and documentation links

### Entities (Object Types)

#### Core Objects
- [[orcaflex/entities/Line.md|Line]] — Flexible line object for risers, moorings, cables, pipelines: lumped-mass FE model with 6 DOF per node
- [[orcaflex/entities/Vessel.md|Vessel]] — Floating body with RAO-based motion, drift/QTF loads, mooring connections
- [[orcaflex/entities/6DBuoy.md|6D Buoy]] — General-purpose rigid body with 3 subtypes: Lumped Buoy, Spar Buoy, Towed Fish
- [[orcaflex/entities/3DBuoy.md|3D Buoy]] — Simple buoy with 3 translational DOFs (no rotations)
- [[orcaflex/entities/LineType.md|Line Type]] — Structural/hydrodynamic property template for lines; 7 categories via wizard
- [[orcaflex/entities/VesselType.md|Vessel Type]] — Hydrodynamic database (RAOs, QTFs, added mass/damping) imported from diffraction software
- [[orcaflex/entities/Constraint.md|Constraint]] — Connection between objects with calculated DOFs, imposed motion, or curvilinear coordinates
- [[orcaflex/entities/Turbine.md|Turbine]] — Wind/tidal turbine with BEM/UA aerodynamics, blades, generator, tower
- [[orcaflex/entities/Shape.md|Shape]] — Geometric objects (blocks, cylinders, planes, etc.) for contact surfaces and visual aids
- [[orcaflex/entities/Winch.md|Winch]] — Winch mechanism for payout/haul-in of line with tension or length control
- [[orcaflex/entities/Link.md|Link]] — Simple spring/damper/tether connection between two objects

#### 6D Buoy Subtypes
- [[orcaflex/entities/LumpedBuoy.md|Lumped Buoy]] — Simplest 6D buoy: mass, inertia, damping matrices
- [[orcaflex/entities/SparBuoy.md|Spar Buoy]] — Hydrodynamic spar platform with cylinder-based added mass/damping/drag
- [[orcaflex/entities/TowedFish.md|Towed Fish]] — Hydrodynamic towed equipment (same physics as Spar Buoy, different axis)

#### Line Type Categories
- [[orcaflex/entities/Chain.md|Chain]] — Studless and studlink chain with wizard-derived properties
- [[orcaflex/entities/Ropewire.md|Rope/Wire]] — Synthetic rope and wire rope with MBL-based property derivation
- [[orcaflex/entities/HoseAndUmbilical.md|Hose & Umbilical]] — Flexible hoses and steel wire armour umbilicals
- [[orcaflex/entities/HomogeneousPipe.md|Homogeneous Pipe]] — Pipe category: material + dimensions derive mass/stiffness
- [[orcaflex/entities/LineWithFloats.md|Line With Floats]] — Base line type with attached buoyancy floats (smeared-property approach)
- [[orcaflex/entities/CoverType.md|Cover Type]] — Cover properties for buried line modelling (resistance, mobilisation, ratcheting)
- [[orcaflex/entities/PyModel.md|P-y Model]] — Nonlinear soil lateral resistance curves (API RP 2A, tabular)

#### Attachments
- [[orcaflex/entities/DragChain.md|Drag Chain]] — Hanging chain attachment adding weight, buoyancy, and drag to a line
- [[orcaflex/entities/Clump.md|Clump]] — Concentrated mass/buoyancy/drag at a line node
- [[orcaflex/entities/FlexJoint.md|Flex Joint]] — Rotational stiffness connection at a line end
- [[orcaflex/entities/Stiffener.md|Bend Stiffener]] — Tapered polyurethane element reducing bending at line termination
- [[orcaflex/entities/BendRestrictor.md|Bend Restrictor]] — Mechanical device limiting minimum bend radius (bellmouths, limiters)
- [[orcaflex/entities/StressJoint.md|Stress Joint]] — Tapered steel riser joint modelled as profiled homogeneous pipe

#### Other Object Types
- [[orcaflex/entities/Wing.md|Wing]] — Rectangular lift surface attached to 6D buoys
- [[orcaflex/entities/Support.md|Support]] — Rigid guide cylinders fixed to Vessels or 6D Buoys
- [[orcaflex/entities/MorisonElement.md|Morison Element]] — Cylinders with Morison's equation forces attached to Vessels/6D Buoys

#### Analysis Features
- [[orcaflex/entities/FatigueAnalysis.md|Fatigue Analysis]] — Fatigue damage calculation (regular, rainflow, spectral, SHEAR7 load cases)
- [[orcaflex/entities/CodeCheck.md|Code Check]] — Design code compliance checking (API RP 1111, DNV OS F201, etc.)
- [[orcaflex/entities/VIVAnalysis.md|VIV Analysis]] — Vortex Induced Vibration (SHEAR7, VIVA, wake oscillator, vortex tracking)
- [[orcaflex/entities/ModalAnalysis.md|Modal Analysis]] — Eigenvalue analysis for line natural frequencies and mode shapes

### Concepts (Theory & Workflows)

#### Line Theory
- [[orcaflex/concepts/line-structural-model.md|Line Structural Model]] — Lumped-mass FE model, 5-stage calculation, torsion, compression treatment
- [[orcaflex/concepts/line-pressure-effects.md|Line Pressure Effects]] — Effective tension, wall tension, pressure effects on bending, buoyancy forces
- [[orcaflex/concepts/line-end-conditions.md|Line End Conditions]] — End connection types, orientation conventions, end direction results
- [[orcaflex/concepts/pipe-stress-calculation.md|Pipe Stress Calculation]] — Stress components, stress matrix, von Mises, loading factors

#### Vessel Theory
- [[orcaflex/concepts/vessel-RAOs.md|Vessel RAOs]] — Response Amplitude Operators, phase conventions, quality checks, convolution
- [[orcaflex/concepts/vessel-impulse-response.md|Vessel Impulse Response]] — Convolution integral, retardation function, frequency-dependent added mass
- [[orcaflex/concepts/wave-drift-sum-frequency.md|Wave Drift & Sum Frequency]] — QTF formulation, Newman approximation, drift damping, sum frequency loads
- [[orcaflex/concepts/vessel-frames-of-reference.md|Vessel Frames of Reference]] — Vessel, primary, diffraction, heading, PLF, PLFH frame conventions

#### Environment
- [[orcaflex/concepts/wave-theory.md|Wave Theory]] — Airy, Dean stream function, Stokes' 5th, cnoidal; kinematic stretching; wave-current interaction
- [[orcaflex/concepts/wave-spectra.md|Wave Spectra]] — JONSWAP, ISSC, Ochi-Hubble, Torsethaugen spectra; directional spreading; discretisation
- [[orcaflex/concepts/current-modeling.md|Current Modeling]] — Variation scheme, tabular current, power law, current ramping
- [[orcaflex/concepts/seabed-modeling.md|Seabed Modeling]] — Flat/profiled/3D seabed, elastic soil, nonlinear Randolph-Quiggin soil model

### Source Summaries

#### Lines
- [[orcaflex/source-summaries/Lines.md|Lines]] — Overview of the Line entity, lumped mass model, nodes/segments, sections, attachments, and end connections
- [[orcaflex/source-summaries/Linedata.md|Line data]] — Line input data: torsion, top/bottom end, representation, length/orientation, P-y model, wave calculation, characteristic scales
- [[orcaflex/source-summaries/Lineresults.md|Line results]] — Result categories, specifying result position via arc length/node, cross-section polar coordinates, clearance, result points, line feeding considerations
- [[orcaflex/source-summaries/Lineresults,Positions.md|Line results: Positions]] — Position results: X/Y/Z coordinates, dynamic displacement, layback, VIV offset and A/D, arc length, expansion factor, line feeding arc lengths
- [[orcaflex/source-summaries/Linedata,Analyticcatenary.md|Line data: Analytic catenary]] — Solution grid data: horizontal tension steps, fairlead vertical offset, seabed slope, tolerance
- [[orcaflex/source-summaries/Linedata,Attachments.md|Line data: Attachments]] — Attachment types (clump, drag chain, flex joint, stiffener), positioning, naming
- [[orcaflex/source-summaries/Linedata,Feeding.md|Line data: Feeding]] — Line feeding data: initial arc length, payout rate, ramp, segment factor
- [[orcaflex/source-summaries/Linedata,Mid-lineconnections.md|Line data: Mid-line connections]] — Mid-line node connections to parent objects, restrictions vs end connections
- [[orcaflex/source-summaries/Linedata,Pre-bend.md|Line data: Pre-bend]] — Pre-bend by curvature or bend angle, visualization tools, properties report formula
- [[orcaflex/source-summaries/Linedata,Prescribedstartingshape.md|Line data: Prescribed starting shape]] — Track-based starting shape for step 1 statics, section editing
- [[orcaflex/source-summaries/Linedata,Propertiesreport.md|Line data: Properties report]] — Summary/Details/Compound pages, statics force/moment accuracy
- [[orcaflex/source-summaries/Linedata,Results.md|Line data: Results]] — Results logging toggles, numerical differentiation tradeoffs, range graph axis customisation
- [[orcaflex/source-summaries/Linedata,Splinestartingshape.md|Line data: Spline starting shape]] — Spline-based starting shape with order and control points
- [[orcaflex/source-summaries/Linedata,Staticsconvergence.md|Line data: Statics convergence]] — Convergence control method, tolerance, damping, max iterations
- [[orcaflex/source-summaries/Linedata,Userspecifiedstartingshape.md|Line data: User-specified starting shape]] — User-specified node positions and orientations for step 1 statics
- [[orcaflex/source-summaries/Linedata,VIVdrawing.md|Line data: VIV drawing]] — VIV drawing page for time domain VIV models
- [[orcaflex/source-summaries/Linedata,Appliedloads.md|Applied loads]] — Loads applied directly to line nodes
- [[orcaflex/source-summaries/Linedata,Contents.md|Contents]] — Contents tab: fluid, density, pressure
- [[orcaflex/source-summaries/Linedata,Drawing.md|Drawing]] — Drawing display options
- [[orcaflex/source-summaries/Linedata,Endconnections.md|End connections]] — End A/B connection settings
- [[orcaflex/source-summaries/Linedata,Fluidloads.md|Fluid loads]] — Hydrodynamic/aerodynamic coefficients
- [[orcaflex/source-summaries/Linedata,Seabed.md|Seabed]] — Seabed interaction properties
- [[orcaflex/source-summaries/Linedata,Statics.md|Statics]] — Static analysis convergence settings
- [[orcaflex/source-summaries/Linedata,Structure.md|Structure]] — Structural properties (bending, torsion, axial)
- [[orcaflex/source-summaries/Lineresults,Analyticcatenary.md|Line results: Analytic catenary]] — Positions, angles, forces, end loads specific to analytic catenary lines
- [[orcaflex/source-summaries/Lineresults,Angles.md|Line results: Angles]] — Azimuth/declination/gamma, dynamic rotation, twist, end force directions, VIV boundary layer
- [[orcaflex/source-summaries/Lineresults,Codechecks.md|Line results: Code checks]] — Six code check standards (API RP 2RD, API STD 2RD, API RP 1111, DNV ST F101, DNV OS F201, PD 8010)
- [[orcaflex/source-summaries/Lineresults,Contact.md|Line results: Contact]] — Line clearance, clashing, line/solid/seabed contact, P-y, covered section results
- [[orcaflex/source-summaries/Lineresults,Contents.md|Line results: Contents]] — Contents density, temperature, pressure, flow rate, velocity
- [[orcaflex/source-summaries/Lineresults,Fluidloads.md|Line results: Fluid loads]] — Sea surface, relative velocity, drag/lift/Morison forces, Strouhal/Reynolds, wake, slam
- [[orcaflex/source-summaries/Lineresults,Moments.md|Line results: Moments]] — Bend moment, curvature, bend radius, normalised curvature, torque
- [[orcaflex/source-summaries/Lineresults,Motions.md|Line results: Motions]] — Velocity, acceleration (global and node axes), acceleration relative to gravity
- [[orcaflex/source-summaries/Lines,Analyticcatenary.md|Lines: Analytic catenary]] — Solution grid concept, bilinear interpolation/extrapolation, scope and limitations
- [[orcaflex/source-summaries/Lines,Analyticcatenarycompatibility.md|Lines: Analytic catenary compatibility]] — Compatibility list: 8 compatible, 13 blocked, 18 ignored line type, 19 ignored line features
- [[orcaflex/source-summaries/Lineresults,Endloads.md|End loads]] — Forces at line endpoints
- [[orcaflex/source-summaries/Lineresults,Forces.md|Forces]] — Distributed forces along line
- [[orcaflex/source-summaries/Lineresults,Stressstrain.md|Stress/strain]] — Stress and strain results
- [[orcaflex/source-summaries/Linesetupwizard.md|Line setup wizard]] — Multi-line configuration wizard, two modes, Newton's method convergence, automation

#### Vessel
- [[orcaflex/source-summaries/Vessels.md|Vessels overview]] — Vessel object overview
- [[orcaflex/source-summaries/Vesseldata.md|Vessel data]] — Vessel data form
- [[orcaflex/source-summaries/Vesselmodellingoverview.md|Vessel modelling overview]] — How vessels are modelled
- [[orcaflex/source-summaries/Vesselresults.md|Vessel results]] — Vessel result outputs
- [[orcaflex/source-summaries/Vesseltypes.md|Vessel types]] — Vessel type definition
- [[orcaflex/source-summaries/Vesseltypes,RAOs.md|Vessel types - RAOs]] — RAO data for vessel types

#### Vessel Data
- [[orcaflex/source-summaries/Vesseldata,Airgap.md|Vessel data: Air gap]] — Air gap reporting points: position in vessel local frame, sea surface scaling factor, minimum clearance report
- [[orcaflex/source-summaries/Vesseldata,Morisonelements.md|Vessel data: Morison elements]] — Morison elements attached to vessel: cylinder collections attracting hydrodynamic loads
- [[orcaflex/source-summaries/Vesseldata,Inertiacompensation.md|Vessel data: Inertia compensation]] — Superstructure inertia compensation: compensating mass/MoI tensor, centre of compensating mass, double-counting avoidance
- [[orcaflex/source-summaries/Vesseldata,Timehistory.md|Vessel data: Time history]] — Time history vessel motion: primary vs superimposed DOFs, datum point, ramping, wave matching
- [[orcaflex/source-summaries/Vesseldata,Externallycalculatedprimarymotion.md|Vessel data: Ext. calculated primary motion]] — External function-imposed vessel motion, setup steps, returned struct
- [[orcaflex/source-summaries/Vesseldata,Origindrawing.md|Vessel data: Origin drawing]] — Origin indicator colours: centre of mass, buoyancy, diffraction, current/wind load origins
- [[orcaflex/source-summaries/Vesseldata,Propertiesreport.md|Vessel data: Properties report]] — Length, relative wave direction, statics force/moment accuracy with tolerance equations
- [[orcaflex/source-summaries/Vesseldata,Shadeddrawing.md|Vessel data: Shaded drawing]] — Wire frame to convex hull algorithm, 8 model formats, draw size, culling, mirror
- [[orcaflex/source-summaries/Vesseldata,Supports.md|Vessel data: Supports]] — Rigid cylinders on vessel for line contact at support points
- [[orcaflex/source-summaries/Vesseldata,Appliedloads.md|Vessel data - Applied loads]] — Vessel applied loads
- [[orcaflex/source-summaries/Vesseldata,Calculationdata.md|Vessel data - Calculation data]] — Calculation settings
- [[orcaflex/source-summaries/Vesseldata,Drawing.md|Vessel data - Drawing]] — Drawing options
- [[orcaflex/source-summaries/Vesseldata,Harmonicmotion.md|Vessel data - Harmonic motion]] — Harmonic motion specification
- [[orcaflex/source-summaries/Vesseldata,Prescribedmotion.md|Vessel data - Prescribed motion]] — Prescribed motion specification

#### Vessel Types
- [[orcaflex/source-summaries/Vesseltypes,Structure.md|Vessel types: Structure]] — Vessel type length (Froude scaling), mass and moment of inertia tensor, centre of mass (draught-specific)
- [[orcaflex/source-summaries/Vesseltypes,CheckingRAOs.md|Vessel types: Checking RAOs]] — Complex value polar RAO graphs, amplitude/phase graphs, long-wave limit circle
- [[orcaflex/source-summaries/Vesseltypes,Conventions.md|Vessel types: Conventions]] — Translational/rotational RAO conventions, phase leads/lags, symmetry, QTF data conventions
- [[orcaflex/source-summaries/Vesseltypes,Currentandwindloads.md|Vessel types: Current and wind loads]] — OCIMF drag model, load origin, symmetry, yaw rate drag factors
- [[orcaflex/source-summaries/Vesseltypes,Drawing.md|Vessel types: Drawing]] — Wire frame vertices/edges/panels, wire frame types, edge diameter, import vs external files
- [[orcaflex/source-summaries/Vesseltypes,HowtocheckRAOs.md|Vessel types: How to check RAOs]] — RAO checking procedure, 3 example graphs, common problems
- [[orcaflex/source-summaries/Vesseltypes,Multibodydata.md|Vessel types: Multibody data]] — Hydrodynamic interaction groups, 6N×6N block matrices, Froude scaling constraints
- [[orcaflex/source-summaries/Vesseltypes,Otherdamping.md|Vessel types: Other damping]] — Linear/quadratic damping, frame of reference options, cross-flow drag model
- [[orcaflex/source-summaries/Vesseltypes,RAOdatachecklist.md|Vessel types: RAO data checklist]] — Checklist: origin, phase origin, rotational form, phase units, direction signs
- [[orcaflex/source-summaries/Vesseltypes,SeastatedisturbanceRAOs.md|Vessel types: Sea state disturbance RAOs]] — Velocity potential disturbance RAOs, 5D/2D interpolation, complete grid requirements
- [[orcaflex/source-summaries/Vesseltypes,Shadeddrawing.md|Vessel types: Shaded drawing]] — Type-level shaded drawing plus vessel length scaling
- [[orcaflex/source-summaries/Vesseltypes,Stiffness,addedmassanddamping.md|Vessel types: Stiffness, added mass and damping]] — Displacement/sectional stiffness methods, frequency-dependent data, IRF parameters
- [[orcaflex/source-summaries/Vesseltypes,WavedriftandsumfrequencyQTFs.md|Vessel types: Wave drift and sum frequency QTFs]] — Newman vs full QTF methods, unidirectional/bidirectional data, symmetry

#### Vessel Mooring & Reports
- [[orcaflex/source-summaries/Vesselmooringstiffnesscalculation.md|Vessel mooring stiffness calculation]] — 6N×6N mooring stiffness matrix via Guyan reduction, excludes hydrostatic stiffness
- [[orcaflex/source-summaries/Vesselresponsereports.md|Vessel response reports]] — Displacement RAO reporting, spectral response, storm duration, Z above wave

#### Line Types
- [[orcaflex/source-summaries/Linetypes,Data.md|Line types: Data]] — Line types data form: view modes (individual, all, external function parameters), categories (homogeneous pipe, equivalent line, general)
- [[orcaflex/source-summaries/Linetypewizard.md|Line type wizard]] — 3-stage wizard tool for deriving line type data from basic structure data; covers chain, rope/wire, line with floats, homogeneous pipe, hose, umbilical
- [[orcaflex/source-summaries/Chain.md|Chain]] — Studless and studlink chain line type properties: diametric factors, mass/length, stiffness, drag and added mass coefficients
- [[orcaflex/source-summaries/Chain,Data.md|Chain: Data]] — Chain wizard input data: bar diameter and link type (studlink or studless)
- [[orcaflex/source-summaries/Homogeneouspipe.md|Homogeneous pipe]] — Derivation of homogeneous pipe line type properties: mass, axial, bending and torsional stiffness equations
- [[orcaflex/source-summaries/Homogeneouspipe,Data.md|Homogeneous pipe: Data]] — Homogeneous pipe wizard input: material (steel/titanium/HDPE/user-specified), outer diameter, wall thickness, Young's modulus, Poisson ratio
- [[orcaflex/source-summaries/Ropewire.md|Rope/wire]] — Rope/wire overview: 5 construction types, Marlow Ropes catalogue basis, nominal diameter d
- [[orcaflex/source-summaries/Ropewire,Data.md|Rope/wire: Data]] — Rope/wire wizard input: nominal diameter and construction type
- [[orcaflex/source-summaries/Hosesandumbilicals.md|Hoses and umbilicals]] — Three hose categories (high/low pressure, fold-flat) and umbilical; empirical power-law relationships y = a d^b
- [[orcaflex/source-summaries/Linewithfloats.md|Line with floats]] — Smeared buoyancy approach; properties derived vs inherited from base line type
- [[orcaflex/source-summaries/Linewithfloats,Data.md|Line with floats: Data]] — Wizard input: base line type, float geometry, mass, drag and added mass coefficients
- [[orcaflex/source-summaries/Covertypes.md|Cover types]] — Buried line cover properties: resistance scale, normalised resistance, mobilisation scale, downward stiffness, ratcheting length; cover load models (Python variable data)

#### Theory

##### Line Theory — Structural Model
- [[orcaflex/source-summaries/Linetheory,Overview.md|Line theory: Overview]] — Introduction to line theory, scope and navigation hub
- [[orcaflex/source-summaries/Linetheory,Structuralmodeldetails.md|Line theory: Structural model]] — Three spring-damper types (axial, bending, torsional), five-stage force/moment calculation
- [[orcaflex/source-summaries/Linetheory,Calculationstage1tensionforces.md|Stage 1: Tension forces]] — Effective tension, wall tension (linear/nonlinear/static-dynamic), Poisson effect, torque coupling, numerical damping
- [[orcaflex/source-summaries/Linetheory,Calculationstage2bendmoments.md|Stage 2: Bend moments]] — Curvature, linear/nonlinear isotropic bending, non-isotropic bending, elastic vs hysteretic bending models
- [[orcaflex/source-summaries/Linetheory,Calculationstage3shearforces.md|Stage 3: Shear forces]] — Shear from bend moment variation, stiff rod model
- [[orcaflex/source-summaries/Linetheory,Calculationstage4torsionmoments.md|Stage 4: Torsion moments]] — Twist angle, segment orientation, linear/nonlinear torsional stiffness
- [[orcaflex/source-summaries/Linetheory,Calculationstage5totalload.md|Stage 5: Total load]] — Summation of structural and non-structural loads on each node

##### Line Theory — Pressure, End Effects & Stress
- [[orcaflex/source-summaries/Linetheory,Linepressureeffects.md|Line pressure effects]] — Internal/external pressure effects on effective tension, end caps
- [[orcaflex/source-summaries/Linetheory,Lineendconditions.md|Line end conditions]] — End condition types, pinned/fixed/anchored boundary constraints
- [[orcaflex/source-summaries/Linetheory,Lineendorientation.md|Line end orientation]] — End orientation specification, azimuth and declination
- [[orcaflex/source-summaries/Linetheory,Linelocalorientation.md|Line local orientation]] — Local coordinate frame definition along line length
- [[orcaflex/source-summaries/Linetheory,Treatmentofcompression.md|Treatment of compression]] — Compression handling methods, buckling considerations
- [[orcaflex/source-summaries/Linetheory,Pipestresscalculation.md|Pipe stress calculation]] — Stress components, von Mises, hoop/axial/radial stresses
- [[orcaflex/source-summaries/Linetheory,Pipestressmatrix.md|Pipe stress matrix]] — Stress matrix formulation, principal stresses and directions

##### Line Theory — Advanced Topics
- [[orcaflex/source-summaries/Linetheory,Analyticcatenary.md|Analytic catenary]] — Suspended/laydown catenary equations, seabed friction, clumps, solution method, limitations
- [[orcaflex/source-summaries/Linetheory,Buriedlines.md|Buried lines]] — UHB theory, uplift/downward resistance, normalised resistance curves, mobilisation, ratcheting, cover models, restarts
- [[orcaflex/source-summaries/Linetheory,Buriedlineexamples.md|Buried line examples]] — 6 worked examples: concrete mattress, generic uplift, DNV drained/undrained, Wang post-peak, backfill+rockdump
- [[orcaflex/source-summaries/Linetheory,Clashing.md|Line clashing]] — Clash force formulation (stiffness+damping), force application/reporting, time-step sensitivity
- [[orcaflex/source-summaries/Linetheory,Contentsfloweffects.md|Contents flow effects]] — Centrifugal and Coriolis force derivations for internal pipe flow
- [[orcaflex/source-summaries/Linetheory,Dragchains.md|Drag chains]] — Drag chain equilibrium, normal/axial drag, seabed interaction model
- [[orcaflex/source-summaries/Linetheory,Seabedtangentialresistance.md|Seabed tangential resistance]] — Tangential resistance profiles, trilinear model, unloading stiffness, reversal mechanism, restarts
- [[orcaflex/source-summaries/Linetheory,Interactionwiththeseasurface.md|Sea surface interaction]] — Diagonal-line proportion-wet method for surface-piercing segments, floating hose guidance
- [[orcaflex/source-summaries/Linetheory,Interactionwithseabedandshapes.md|Seabed and shape interaction]] — Penetration reaction forces, damping, friction from seabed and elastic solids
- [[orcaflex/source-summaries/Linetheory,Hydrodynamicandaerodynamicloads.md|Hydrodynamic and aerodynamic loads]] — Three drag formulations (standard, Pode, Eames), lift, added mass (constant/variable), slamming

##### Vessel Theory
- [[orcaflex/source-summaries/Vesseltheory,Framesofreference.md|Frames of reference]] — Coordinate systems, vessel-local and global frames
- [[orcaflex/source-summaries/Vesseltheory,Stiffness,addedmassanddamping.md|Stiffness, added mass and damping]] — Vessel stiffness matrix, frequency-dependent added mass and damping
- [[orcaflex/source-summaries/Vesseltheory,RAOsandphases.md|RAOs and phases]] — Displacement and wave load RAOs, Orcina phase convention, input/output coordinate systems
- [[orcaflex/source-summaries/Vesseltheory,Frequencydomain.md|Frequency domain]] — Wave drift load cross-spectral density, frequency-dependent added mass/damping (Kramers-Kronig), OCIMF linearisation
- [[orcaflex/source-summaries/Vesseltheory,Currentandwindloads.md|Current and wind loads]] — OCIMF method extended for moving vessels, translational drag (6 DOFs), yaw rate drag
- [[orcaflex/source-summaries/Vesseltheory,Impulseresponseandconvolution.md|Impulse response and convolution]] — Time-domain impulse response, convolution integral formulation
- [[orcaflex/source-summaries/Vesseltheory,Inertiacompensation.md|Inertia compensation]] — Superstructure inertia compensation, double-counting avoidance
- [[orcaflex/source-summaries/Vesseltheory,Manoeuvringload.md|Manoeuvring load]] — Manoeuvring load models for vessel dynamics
- [[orcaflex/source-summaries/Vesseltheory,Otherdamping.md|Other damping]] — Additional vessel damping sources beyond radiation
- [[orcaflex/source-summaries/Vesseltheory,RAOqualitychecks.md|RAO quality checks]] — Validation checks for RAO data quality and consistency
- [[orcaflex/source-summaries/Vesseltheory,Seastatedisturbance.md|Sea state disturbance]] — Sea state disturbance vessel RAOs and loads
- [[orcaflex/source-summaries/Vesseltheory,Timedomainpanelpressure.md|Time domain panel pressure]] — Time-domain panel pressure calculations on vessel hulls
- [[orcaflex/source-summaries/Vesseltheory,Vesselrotations.md|Vessel rotations]] — Rotation conventions, Euler angles, large rotation handling
- [[orcaflex/source-summaries/Vesseltheory,Wavedriftandsumfrequencyloads.md|Wave drift and sum frequency loads]] — Second-order wave drift and sum-frequency QTF loads

##### 6D Buoy Theory
- [[orcaflex/source-summaries/6Dbuoytheory,Overview.md|6D buoy theory: Overview]] — 6D buoy theory scope and modelling approaches
- [[orcaflex/source-summaries/6Dbuoytheory,Contactforces.md|Contact forces]] — Contact force models for 6D buoy interactions
- [[orcaflex/source-summaries/6Dbuoytheory,Lumpedbuoyaddedmass,dampinganddrag.md|Lumped buoy: Added mass, damping and drag]] — Added mass, damping and drag formulations for lumped buoys
- [[orcaflex/source-summaries/6Dbuoytheory,Slamforce.md|Slam force]] — Slam force modelling for 6D buoys
- [[orcaflex/source-summaries/6Dbuoytheory,Sparbuoyandtowedfishaddedmassanddamping.md|Spar buoy/towed fish: Added mass and damping]] — Added mass and damping for spar buoys and towed fish
- [[orcaflex/source-summaries/6Dbuoytheory,Sparbuoyandtowedfishdrag.md|Spar buoy/towed fish: Drag]] — Drag formulations for spar buoys and towed fish
- [[orcaflex/source-summaries/3Dbuoytheory.md|3D buoy theory]] — 3D buoy modelling theory and methods
- [[orcaflex/source-summaries/Buoyancyvariationwithdepth.md|Buoyancy variation with depth]] — Buoyancy force variation with submergence depth

##### Environment Theory — Waves
- [[orcaflex/source-summaries/Wavetheory.md|Wave theory]] — Overview of wave theories available in OrcaFlex
- [[orcaflex/source-summaries/Morison'sequation.md|Morison's equation]] — Foundational hydrodynamic equation: Froude-Krylov, added mass, drag components; trapped water vs added mass
- [[orcaflex/source-summaries/Waves,Cnoidaltheory.md|Waves: Cnoidal theory]] — 5th order cnoidal theory (Fenton 1990/1995) for long shallow-water waves; Jacobian elliptic functions, Iwagaki approximation
- [[orcaflex/source-summaries/Waves,Deanstreamfunctiontheory.md|Waves: Dean stream function]] — Dean's stream function wave theory for nonlinear waves

##### Environment Theory — Current, Friction & Damping
- [[orcaflex/source-summaries/Currenttheory.md|Current theory]] — Current profile models and theory
- [[orcaflex/source-summaries/Seabedtheory.md|Seabed theory]] — Seabed interaction models and theory
- [[orcaflex/source-summaries/Seabednonlinearsoilmodeltheory.md|Seabed nonlinear soil model theory]] — Nonlinear soil model for seabed interaction
- [[orcaflex/source-summaries/Frictiontheory.md|Friction theory]] — Friction models and theory for line/seabed interaction
- [[orcaflex/source-summaries/Frictioncoefficientsdata.md|Friction coefficients data]] — Friction coefficient specification and data
- [[orcaflex/source-summaries/Rayleighdamping.md|Rayleigh damping]] — Rayleigh damping formulation: mass and stiffness proportional
- [[orcaflex/source-summaries/Rayleighdamping,Guidance.md|Rayleigh damping: Guidance]] — Guidance on choosing Rayleigh damping coefficients
- [[orcaflex/source-summaries/Slammingtheory.md|Slamming theory]] — Slamming force theory, water impact loads
- [[orcaflex/source-summaries/Variableaddedmass.md|Variable added mass]] — Variable added mass concept overview

##### Turbine Theory
- [[orcaflex/source-summaries/Turbinetheory,Aerodynamicload.md|Turbine theory: Aerodynamic load]] — Blade element momentum theory, aerodynamic loading
- [[orcaflex/source-summaries/Turbinetheory,Blades.md|Turbine theory: Blades]] — Blade modelling, geometry, and structural properties
- [[orcaflex/source-summaries/Turbinetheory,Towerdisturbance.md|Turbine theory: Tower disturbance]] — Tower aerodynamic disturbance effects on blades

##### Other Theory
- [[orcaflex/source-summaries/Shapetheory.md|Shape theory]] — Elastic solid shape theory and modelling
- [[orcaflex/source-summaries/Winchtheory.md|Winch theory]] — Winch modelling theory: drive, braking, pay-out
- [[orcaflex/source-summaries/P-ymodels,Data.md|P-y models: Data]] — P-y soil interaction data specification
- [[orcaflex/source-summaries/P-ymodels,Modellingdetails.md|P-y models: Modelling details]] — P-y curve modelling theory and implementation

##### General Theory & Methods
- [[orcaflex/source-summaries/Variabledata.md|Variable data]] — Variable data system: interpolation, data sources
- [[orcaflex/source-summaries/Variationmodels.md|Variation models]] — Variation model specification for parameter studies
- [[orcaflex/source-summaries/Interpolationmethods.md|Interpolation methods]] — Interpolation methods for variable data
- [[orcaflex/source-summaries/Extremevaluestatisticstheory.md|Extreme value statistics theory]] — Extreme value statistical analysis theory

#### User Interface

##### Program Windows & Model Browser
- [[orcaflex/source-summaries/Themodel.md|The model]] — Model concept overview, object hierarchy
- [[orcaflex/source-summaries/Programwindows.md|Program windows]] — Main program window layout and components
- [[orcaflex/source-summaries/Modelbrowser.md|Model browser]] — Model browser panel: object tree, navigation, groups
- [[orcaflex/source-summaries/Modelbrowserviews.md|Model browser views]] — Types view vs groups view, drag-to-group, data form cycle order
- [[orcaflex/source-summaries/Modelstates.md|Model states]] — Model states: reset, static, dynamic states
- [[orcaflex/source-summaries/Statusbar.md|Status bar]] — Status bar indicators and display

##### Menus
- [[orcaflex/source-summaries/Menus.md|Menus]] — Menu system overview
- [[orcaflex/source-summaries/Filemenu.md|File menu]] — File operations: open, save, import, export
- [[orcaflex/source-summaries/Editmenu.md|Edit menu]] — Edit operations: undo, copy, paste, find
- [[orcaflex/source-summaries/Modelmenu.md|Model menu]] — Model operations: objects, connections, calculation
- [[orcaflex/source-summaries/Calculationmenu.md|Calculation menu]] — Calculation commands: statics, dynamics, modal
- [[orcaflex/source-summaries/Graphmenu.md|Graph menu]] — Graph operations and management
- [[orcaflex/source-summaries/Resultsmenu.md|Results menu]] — Results generation and export
- [[orcaflex/source-summaries/Replaymenu.md|Replay menu]] — Replay control menu
- [[orcaflex/source-summaries/Toolsmenu.md|Tools menu]] — Tools: wizards, utilities, preferences access
- [[orcaflex/source-summaries/Viewmenu.md|View menu]] — View management: windows, toolbars, view control
- [[orcaflex/source-summaries/Windowmenu.md|Window menu]] — Window arrangement and management
- [[orcaflex/source-summaries/Workspacemenu.md|Workspace menu]] — Workspace save, load, and management
- [[orcaflex/source-summaries/Helpmenu.md|Help menu]] — Help menu reference
- [[orcaflex/source-summaries/Toolbar.md|Toolbar]] — Toolbar buttons and their functions

##### Views & Graphics
- [[orcaflex/source-summaries/3Dviews.md|3D views]] — 3D model visualization overview
- [[orcaflex/source-summaries/Navigatingin3Dviews.md|Navigating in 3D views]] — Mouse/keyboard navigation: pan, rotate, zoom
- [[orcaflex/source-summaries/Howobjectsaredrawn.md|How objects are drawn]] — Complete wire frame and shaded drawing catalogue for all object types
- [[orcaflex/source-summaries/Shadedgraphics.md|Shaded graphics]] — PBR rendering: sea surface, sky, seabed, shadows, DirectX 12
- [[orcaflex/source-summaries/Viewfilters.md|View filters]] — Per-view regex filtering (PCRE): 13 filterable properties
- [[orcaflex/source-summaries/Viewfilterexamples.md|View filter examples]] — Three worked examples of view filter usage
- [[orcaflex/source-summaries/Viewparameters.md|View parameters]] — View position, angles, size, projection, graphics mode
- [[orcaflex/source-summaries/Viewcontrol.md|View control]] — Toolbar buttons for view manipulation: rotate, zoom, mode
- [[orcaflex/source-summaries/Printing,copyingandexportingviews.md|Printing, copying and exporting views]] — 3D view output: copy, print, export with aspect ratio guidance

##### Data Forms & Editing
- [[orcaflex/source-summaries/Dataforms.md|Data forms]] — Data form system overview
- [[orcaflex/source-summaries/Dataformediting.md|Data form editing]] — Editing data forms: keyboard shortcuts and navigation
- [[orcaflex/source-summaries/Allobjectsdataform.md|All objects data form]] — Combined data form: connections mode, polar coordinates, characteristic scales
- [[orcaflex/source-summaries/Comparingdata.md|Comparing data]] — Comparing data files with WinMerge: parameter syntax
- [[orcaflex/source-summaries/Datafiles.md|Data files]] — OrcaFlex data file formats and management
- [[orcaflex/source-summaries/Spreadsheets.md|Spreadsheets]] — Spreadsheet views and export formats
- [[orcaflex/source-summaries/Textwindows.md|Text windows]] — Text-based data windows: statics progress display
- [[orcaflex/source-summaries/Selectingobjects.md|Selecting objects]] — Object selection: hot zones, cycle-through-selection
- [[orcaflex/source-summaries/Draggingobjects.md|Dragging objects]] — Drag manipulation: minimum drag distance, locking, coordinate frames
- [[orcaflex/source-summaries/Mouseandkeyboardactions.md|Mouse and keyboard actions]] — Complete shortcut reference: 10 tables covering all windows and modes

##### Graphs & Replays
- [[orcaflex/source-summaries/Graphs.md|Graphs]] — Graph windows: popup menu, auto-update, replay scrubbing, printing
- [[orcaflex/source-summaries/Modifyinggraphs.md|Modifying graphs]] — Graph customisation: box zoom, axes, labels, curves, legend
- [[orcaflex/source-summaries/Replays.md|Replays]] — Replay system overview
- [[orcaflex/source-summaries/Replaycontrol.md|Replay control]] — Replay playback controls and transport
- [[orcaflex/source-summaries/Replayparameters.md|Replay parameters]] — Replay configuration parameters
- [[orcaflex/source-summaries/Customreplays.md|Custom replays]] — Custom replay creation and configuration
- [[orcaflex/source-summaries/Customreplaywizard.md|Custom replay wizard]] — Wizard for creating custom replays

##### Workspaces & Preferences
- [[orcaflex/source-summaries/Workspaces.md|Workspaces]] — Workspace save/load: window layout persistence
- [[orcaflex/source-summaries/Preferences.md|Preferences]] — Application preferences: all configurable settings

##### Importing & File Operations
- [[orcaflex/source-summaries/Importing3Dmodels.md|Importing 3D models]] — Importing 3D model files for shaded graphics
- [[orcaflex/source-summaries/Importingwireframedrawingdata.md|Importing wire frame drawing data]] — Importing wire frame geometry data

#### Static & Dynamic Analysis

##### Statics
- [[orcaflex/source-summaries/Staticanalysis.md|Static analysis]] — Static equilibrium calculation: overview
- [[orcaflex/source-summaries/Buoyandvesselstatics.md|Buoy and vessel statics]] — Buoy/vessel inclusion in static analysis, convergence guidance
- [[orcaflex/source-summaries/Linestatics.md|Line statics]] — Two-step process, global policies, per-line methods, unstable equilibrium detection
- [[orcaflex/source-summaries/Linestatics,Whichmethodtouse.md|Line statics: Which method to use]] — Choosing between line statics methods
- [[orcaflex/source-summaries/Linestatics,Catenary.md|Line statics: Catenary]] — Ignores bend/torsional stiffness, seabed touchdown limitations
- [[orcaflex/source-summaries/Linestatics,Fullstatics.md|Line statics: Full statics]] — Step 2 method including all forces, recommended for most cases
- [[orcaflex/source-summaries/Linestatics,Prescribed.md|Line statics: Prescribed]] — Prescribed method for pull-in analyses via seabed track
- [[orcaflex/source-summaries/Linestatics,Quick.md|Line statics: Quick]] — Crude catenary for reset state 3D view, only weight and axial elasticity
- [[orcaflex/source-summaries/Linestatics,Spline.md|Line statics: Spline]] — Bezier curve with control points, scaled to as-laid tension
- [[orcaflex/source-summaries/Linestatics,Userspecifiedstartingshape.md|Line statics: User-specified starting shape]] — Deprecated; restart analyses preferred

##### Dynamics
- [[orcaflex/source-summaries/Dynamicanalysis.md|Dynamic analysis]] — Hub page: frequency domain vs time domain, simulation stages, time origins
- [[orcaflex/source-summaries/Dynamicanalysis,Timedomainsolution.md|Dynamic analysis: Time domain]] — Time domain dynamic simulation overview
- [[orcaflex/source-summaries/Dynamicanalysis,Frequencydomainsolution.md|Dynamic analysis: Frequency domain]] — Linear transfer functions, MMSE equivalent linearisation, convergence criteria, statistics, regular wave mode
- [[orcaflex/source-summaries/Dynamicanalysis,Quasi-dynamicanalysis.md|Dynamic analysis: Quasi-dynamic]] — Quasi-dynamic analysis using analytic catenary for mooring
- [[orcaflex/source-summaries/Dynamicanalysis,Ramping.md|Dynamic analysis: Ramping]] — Ramping function R=r³(6r²-15r+10), smooth build-up, ramping down
- [[orcaflex/source-summaries/Dynamicanalysis,Timehistorysynthesis.md|Dynamic analysis: Time history synthesis]] — Synthesising deterministic realisations from frequency domain, phase assignment
- [[orcaflex/source-summaries/Spectralresponseanalysis.md|Spectral response analysis]] — FFT-based RAO calculation from time domain random wave simulation

##### Other Dynamics
- [[orcaflex/source-summaries/Timedomainfiltering.md|Time domain filtering]] — Second order Butterworth digital filter for separating low/high frequency signals
- [[orcaflex/source-summaries/Timedomainmodels.md|Time domain models]] — Common data for 4 VIV models: time step vs Strouhal period, filter, VIV diameter, drag amplification
- [[orcaflex/source-summaries/Useofdiffractionanalysisdata.md|Use of diffraction analysis data]] — Double-counting risk with QTF data, prevention via filtering

#### Results
- [[orcaflex/source-summaries/Results,Producingresults.md|Results: Producing results]] — Central select results form: all result types, objects, periods, spike logging
- [[orcaflex/source-summaries/Results,Selectingresults.md|Results: Selecting results]] — Hub for variable selection, links to all object result pages
- [[orcaflex/source-summaries/Results,PresentingOrcaFlexresults.md|Results: Presenting results]] — Tips for PowerPoint: paste special metafile, AVI video clips
- [[orcaflex/source-summaries/Results,TimehistoryandXYgraphs.md|Results: Time history and XY graphs]] — Time histories, XY graphs, range jump suppression, rainflow associated mean
- [[orcaflex/source-summaries/Results,Rangegraphs.md|Results: Range graphs]] — Envelope/std dev/extremes graphs along line/turbine arc length
- [[orcaflex/source-summaries/Results,Spectraldensitygraphs.md|Results: Spectral density graphs]] — One-sided PSD graphs via Fourier transform
- [[orcaflex/source-summaries/Results,Spectralresponsegraphs.md|Results: Spectral response graphs]] — RAO/transfer function amplitude graphs
- [[orcaflex/source-summaries/Results,Cyclehistograms.md|Results: Cycle histograms]] — Rainflow cycle-counting histograms with configurable bins
- [[orcaflex/source-summaries/Results,Statistics.md|Results: Statistics]] — Time domain and frequency domain statistics: MPM, spectral moments, process components
- [[orcaflex/source-summaries/Results,Extremevaluestatisticsresults.md|Results: Extreme value statistics]] — Rayleigh/Weibull/GPD extreme value fitting with diagnostic graphs
- [[orcaflex/source-summaries/Results,Linkedstatistics.md|Results: Linked statistics]] — Relates min/max across multiple variables with spectral moments
- [[orcaflex/source-summaries/Results,Instantaneousvaluetables.md|Results: Instantaneous value tables]] — Snapshot results at current simulation/replay time
- [[orcaflex/source-summaries/Results,Staticstatetables.md|Results: Static state tables]] — Static configuration value tables
- [[orcaflex/source-summaries/Results,Airgapreport.md|Results: Air gap report]] — Minimum air gap report at vessel reporting points
- [[orcaflex/source-summaries/Results,Lineclashingreport.md|Results: Line clashing report]] — Detailed clash event report with summary and detail tables
- [[orcaflex/source-summaries/Timehistorydata.md|Time history data]] — External/internal time history data input system, file format rules, preview
- [[orcaflex/source-summaries/Results,Summary.md|Results summary]] — Summary of results

#### Model Building

##### General Data
- [[orcaflex/source-summaries/Generaldata.md|General data]] — Model type, parent/restart, units (SI/US/user), inertial vs non-inertial mass
- [[orcaflex/source-summaries/Generaldata,Analysis.md|General data: Analysis]] — Stages, ramp, time history import, rigid connections
- [[orcaflex/source-summaries/Generaldata,Statics.md|General data: Statics]] — Buoy DOF, starting velocity, line statics policies, convergence parameters
- [[orcaflex/source-summaries/Generaldata,Dynamics.md|General data: Dynamics]] — Explicit/implicit/frequency domain, limitations lists
- [[orcaflex/source-summaries/Generaldata,Explicitintegration.md|General data: Explicit integration]] — Inner/outer time steps, recommendations, auto time step
- [[orcaflex/source-summaries/Generaldata,Implicitintegration.md|General data: Implicit integration]] — Variable/constant time step, tolerance, maximum iterations
- [[orcaflex/source-summaries/Generaldata,Frequencydomain.md|General data: Frequency domain]] — Solution frequencies, convergence damping equation
- [[orcaflex/source-summaries/Generaldata,Numericaldamping.md|General data: Numerical damping]] — Line target damping (tension/bending/torsion), explicit only
- [[orcaflex/source-summaries/Generaldata,Jacobians.md|General data: Jacobians]] — Buffering policy string, perturbation factor, indeterminate models
- [[orcaflex/source-summaries/Generaldata,Responsecalculation.md|General data: Response calculation]] — Spectral response period (from/to times)
- [[orcaflex/source-summaries/Generaldata,Restartstate.md|General data: Restart state]] — Recording times, periodic retention, Python recording test
- [[orcaflex/source-summaries/Generaldata,Reset.md|General data: Reset]] — Analytic catenary vs quick line drawing in reset, fallback rules
- [[orcaflex/source-summaries/Generaldata,Logging.md|General data: Logging]] — Target/actual sample interval, single vs double precision, partial logging
- [[orcaflex/source-summaries/Generaldata,Postcalculationactions.md|General data: Post calculation actions]] — In-process Python, command scripts, full examples, debugging
- [[orcaflex/source-summaries/Generaldata,Userdefinedresults.md|General data: User defined results]] — Full Python API: declaration, calculation, 6 examples, frequency domain
- [[orcaflex/source-summaries/Generaldata,Results.md|General data: Results]] — Spectral density, time history synthesis, solver stats, timing API
- [[orcaflex/source-summaries/Generaldata,Propertiesreport.md|General data: Properties report]] — Simulation duration, log stats, file size estimate, timing
- [[orcaflex/source-summaries/Generaldata,Drawing.md|General data: Drawing]] — Pen, north direction, default view parameters

##### Modelling
- [[orcaflex/source-summaries/Modellingintroduction.md|Modelling introduction]] — 9 object types, 6 analysis types, modelling philosophy
- [[orcaflex/source-summaries/Coordinatesystems.md|Coordinate systems]] — Global/local frames, right-hand rule, GXYZ/Lxyz/Exyz, plane notation
- [[orcaflex/source-summaries/Directionconventions.md|Direction conventions]] — Azimuth/declination 3D system, global vs local-relative directions, sign conventions
- [[orcaflex/source-summaries/Datafields.md|Data fields]] — All 7 field types, infinity values, formula prefix, expression evaluator
- [[orcaflex/source-summaries/Creatinganddestroyingobjects.md|Creating and destroying objects]] — Toolbar/menu creation, CTRL+C/V copy, DELETE, undo
- [[orcaflex/source-summaries/Modellingbendrestrictors.md|Modelling bend restrictors]] — Bend restrictor modelling approach and data
- [[orcaflex/source-summaries/Modellingcompressioninflexibles.md|Modelling compression in flexibles]] — Compression modelling for flexible risers
- [[orcaflex/source-summaries/Modellinglinefeeding.md|Modelling line feeding]] — Line feeding simulation: payout, growth, segment factor
- [[orcaflex/source-summaries/Modellingnonlinearhomogeneouspipes.md|Modelling nonlinear homogeneous pipes]] — Nonlinear material behaviour for homogeneous pipes
- [[orcaflex/source-summaries/Modellingspoolpieces.md|Modelling spool pieces]] — Spool piece modelling techniques
- [[orcaflex/source-summaries/Modellingstressjoints.md|Modelling stress joints]] — Stress joint modelling approach
- [[orcaflex/source-summaries/Modellingvesselslowdrift.md|Modelling vessel slow drift]] — Slow drift motion modelling for vessels

##### Line Contact
- [[orcaflex/source-summaries/Linecontact,Data.md|Line contact: Data]] — Line contact data specification
- [[orcaflex/source-summaries/Linecontact,Modelling.md|Line contact: Modelling]] — Line contact modelling approach and theory

##### Object Connections & Tags
- [[orcaflex/source-summaries/Objectconnections.md|Object connections]] — 4 connection types, parent/child roles, connection coordinates, chaining rules
- [[orcaflex/source-summaries/Connectingobjects.md|Connecting objects]] — How objects connect
- [[orcaflex/source-summaries/Objecttags.md|Object tags]] — Name/value pairs, YAML import/export, Python code example, batch script integration

##### Restart Analyses
- [[orcaflex/source-summaries/Restartanalyses.md|Restart analyses]] — Restart analysis concept, parent/child model relationship
- [[orcaflex/source-summaries/Transferringparentmodelstateforrestartanalyses.md|Transferring parent model state]] — State transfer mechanics for restart analyses

#### Environment

##### Wave Spectra & Data
- [[orcaflex/source-summaries/Environment.md|Environment]] — Top-level environment data overview
- [[orcaflex/source-summaries/Environment,DataforGaussianswellspectrum.md|Gaussian swell spectrum]] — Gaussian swell spectrum data: 3 parameters
- [[orcaflex/source-summaries/Environment,DataforJONSWAPandISSCspectra.md|JONSWAP and ISSC spectra]] — JONSWAP/ISSC spectrum data: 3 parameter modes, gamma options
- [[orcaflex/source-summaries/Environment,DataforOchi-Hubblespectrum.md|Ochi-Hubble spectrum]] — Ochi-Hubble bimodal spectrum: wind/swell components
- [[orcaflex/source-summaries/Environment,DataforTorsethaugenspectrum.md|Torsethaugen spectrum]] — Torsethaugen double-peaked spectrum: wind-sea/swell dominance logic
- [[orcaflex/source-summaries/Environment,Dataforrandomwaves.md|Random waves data]] — Random wave parameters: spectral discretization, directional spreading, spectral moments
- [[orcaflex/source-summaries/Environment,Dataforregularwaves.md|Regular waves data]] — Regular wave parameters: height, period, direction
- [[orcaflex/source-summaries/Environment,Dataforresponsecalculation.md|Response calculation data]] — Truncated white noise spectrum, FFT frequency limits
- [[orcaflex/source-summaries/Environment,Datafortimehistorywaves.md|Time history waves data]] — 4-step FFT pipeline, zero padding, extrapolation warnings
- [[orcaflex/source-summaries/Environment,Dataforuserdefinedwavespectrum.md|User-defined wave spectrum]] — Linear interpolation rules, Hs/Tz from spectral moments
- [[orcaflex/source-summaries/Environment,Dataforuserspecifiedwavecomponents.md|User-specified wave components]] — Frequency/amplitude/phase component definition
- [[orcaflex/source-summaries/Environment,Wavecalculation.md|Wave calculation]] — 3 methods: exact, instantaneous interpolation, static interpolation; stretching compatibility
- [[orcaflex/source-summaries/Environment,Wavespreview.md|Waves preview]] — List events, view profile, autocorrelation, horizontal velocity, zero-crossing stats
- [[orcaflex/source-summaries/Environment,Wavedata.md|Wave data]] — Wave data form

##### Wave Theory & Kinematics
- [[orcaflex/source-summaries/Waves,Breakingwaves.md|Breaking waves]] — Wave breaking criteria and treatment
- [[orcaflex/source-summaries/Waves,Handlingofcurrent.md|Handling of current]] — Current treatment in wave kinematics
- [[orcaflex/source-summaries/Waves,Kinematicstretching.md|Kinematics stretching]] — Extrapolation, stretching methods; discontinuity warning for MWL-straddling objects
- [[orcaflex/source-summaries/Waves,Nonlinearwavetheories.md|Nonlinear wave theories]] — Available nonlinear wave theory options
- [[orcaflex/source-summaries/Waves,Particlekinematics.md|Particle kinematics]] — Wave particle velocity and acceleration
- [[orcaflex/source-summaries/Waves,Physicallyimplausiblesolutions.md|Physically implausible solutions]] — Detection and handling of unrealistic wave solutions
- [[orcaflex/source-summaries/Waves,Rangesofapplicability.md|Ranges of applicability]] — Applicability limits for each wave theory
- [[orcaflex/source-summaries/Waves,Seabedeffects.md|Seabed effects]] — Seabed influence on wave kinematics
- [[orcaflex/source-summaries/Waves,Stokes'5th.md|Stokes\' 5th]] — Stokes 5th order wave theory details
- [[orcaflex/source-summaries/Waves,Wavespectra.md|Wave spectra]] — All 5 spectrum definitions: JONSWAP, ISSC, Gaussian swell, Ochi-Hubble, Torsethaugen
- [[orcaflex/source-summaries/Windspectra.md|Wind spectra]] — NPD, API, ESDU wind spectra: turbulence intensity formulation

##### Seabed, Current & Sea Data
- [[orcaflex/source-summaries/Environment,Drawing.md|Environment: Drawing]] — Visualisation: pens, shaded graphics, clouds, seabed rendering, tabular current/wind vector fields
- [[orcaflex/source-summaries/Environment,Modellingdesignwaves.md|Modelling design waves]] — Design wave derivation: fetch-limited/duration-limited equations (Carter 1982), Hmax, Tucker guidance
- [[orcaflex/source-summaries/Environment,Results.md|Environment results]] — Elevation, velocity/acceleration components, current/wind speed, static pressure
- [[orcaflex/source-summaries/Environment,Seabeddata.md|Seabed data]] — 3 shape types (flat/profile/3D), elastic/nonlinear soil model, su(z) formula
- [[orcaflex/source-summaries/Environment,Seadata.md|Sea data]] — Sea surface Z, kinematic viscosity, temperature, 3 Reynolds number options
- [[orcaflex/source-summaries/Environment,Seadensitydata.md|Sea density data]] — Constant/bulk modulus/interpolated vertical variation, horizontal variation factor
- [[orcaflex/source-summaries/Environment,Settinguparandomsea.md|Setting up a random sea]] — 4-step procedure, spectrum selection, component count, scaling rules
- [[orcaflex/source-summaries/Environment,Tabularcurrentdata.md|Tabular current data]] — 10-column grid table, barycentric interpolation, ditto shorthand
- [[orcaflex/source-summaries/Environment,Variationschemecurrentdata.md|Variation scheme current data]] — Interpolated profile method, power law method, rotation interpolation
- [[orcaflex/source-summaries/Environment,Wavedriftfrequencies.md|Wave drift frequencies]] — Arithmetic/geometric progression, sensitivity study recommendation
- [[orcaflex/source-summaries/Environment,Currentdata.md|Current data]] — Current profile data
- [[orcaflex/source-summaries/Environment,Winddata.md|Wind data]] — Wind data form

##### Wave Scatter Conversion
- [[orcaflex/source-summaries/Wavescatterconversion,Introduction.md|Wave scatter conversion: Introduction]] — Longuet-Higgins (1983) conversion, self-contained sub-program, .sct files
- [[orcaflex/source-summaries/Wavescatterconversion,Data.md|Wave scatter conversion: Data]] — Sea state table (ISSC/JONSWAP only), 3 JONSWAP parameter modes, regular wave bins
- [[orcaflex/source-summaries/Wavescatterconversion,Output.md|Wave scatter conversion: Output]] — Spreadsheet sheets, 2 automation methods (text data files/batch script), fatigue export
- [[orcaflex/source-summaries/Wavescatterconversion,Theory.md|Wave scatter conversion: Theory]] — Bin construction, Longuet-Higgins joint PDF p(R,S,Z) in m0/m1/m2, conditional probability integral

#### Line Types

##### Chain
- [[orcaflex/source-summaries/Chain,Mechanicalproperties.md|Chain: Mechanical properties]] — Mass, Young's modulus, MBL formula (c d²(44-80d)), grade constants, derived bar length
- [[orcaflex/source-summaries/Chain,Outer,innerandcontactdiameters.md|Chain: Outer/inner/contact diameters]] — OD (1.80d/1.89d studless/studlink), contact diameter (3.35d/3.60d)
- [[orcaflex/source-summaries/Chain,Axialandbendingstiffness.md|Chain: Axial and bending stiffness]] — A = 2(πd²/4), EA equations (studless: 0.854×10⁸ d² kN; studlink: 1.010×10⁸ d² kN)
- [[orcaflex/source-summaries/Chain,Addedmass.md|Chain: Added mass]] — Ca equation, Caₙ=1.0, Caₐ=0.5 (Bureau Veritas NR 493)
- [[orcaflex/source-summaries/Chain,Drag.md|Chain: Drag]] — Drag coefficient table per DNV OS E301 (normal Cd: 2.4/2.6, axial Cd: 1.15/1.4)
- [[orcaflex/source-summaries/Chain,Stressdiametersandallowablestress.md|Chain: Stress diameters and allowable stress]] — Both set to ~; stress results not meaningful for chain

##### Rope/Wire
- [[orcaflex/source-summaries/Ropewire,Massperunitlength.md|Rope/wire: Mass per unit length]] — Mass equations for all 5 types (nylon 0.6476 d² through wire+core 3.9897 d² te/m)
- [[orcaflex/source-summaries/Ropewire,Outer,innerandcontactdiameters.md|Rope/wire: Outer/inner/contact diameters]] — Effective OD (0.80d-0.86d), average material density table
- [[orcaflex/source-summaries/Ropewire,Axialandbendingstiffness.md|Rope/wire: Axial and bending stiffness]] — Stiffness equations for all 5 rope types, fibre rope conditioning factors
- [[orcaflex/source-summaries/Ropewire,Minimumbreakingloads.md|Rope/wire: Minimum breaking loads]] — Full MBL table (6 rows incl. wet nylon), 15% wet strength loss note
- [[orcaflex/source-summaries/Ropewire,Stressdiametersandallowablestress.md|Rope/wire: Stress diameters and allowable stress]] — Both set to ~; stress results not meaningful for ropes/wires

##### Hoses & Umbilicals
- [[orcaflex/source-summaries/Hosesandumbilicals,Axialandbendingstiffness.md|Hoses/umbilicals: Axial and bending stiffness]] — Stiffness equations by hose type (HP/LP/fold-flat) + umbilical
- [[orcaflex/source-summaries/Hosesandumbilicals,Massperunitlength.md|Hoses/umbilicals: Mass per unit length]] — Mass equations: linear in ID for hoses; quadratic in OD for umbilicals
- [[orcaflex/source-summaries/Hosesandumbilicals,Outer,innerandcontactdiameters.md|Hoses/umbilicals: Diameters]] — OD-from-ID formulae per hose type; umbilical ID=0
- [[orcaflex/source-summaries/Hosesandumbilicals,Dataforhoses.md|Hoses/umbilicals: Data for hoses]] — Wizard inputs: inner diameter + hose type (3 categories)
- [[orcaflex/source-summaries/Hosesandumbilicals,Dataforumbilicals.md|Hoses/umbilicals: Data for umbilicals]] — Wizard input: outer diameter only
- [[orcaflex/source-summaries/Hosesandumbilicals,Stressdiametersandallowablestress.md|Hoses/umbilicals: Stress diameters]] — All set to ~; stress results not meaningful

##### Line with Floats
- [[orcaflex/source-summaries/Linewithfloats,Propertiesofbaselinetype.md|Line with floats: Properties of base line type]] — Notation: ODₗ, IDₗ, mₗ, dₙₗ, dₐₗ, drag/Ca coefficients
- [[orcaflex/source-summaries/Linewithfloats,Propertiesofthefloats.md|Line with floats: Properties of the floats]] — Notation: l_f, d_f, ρ_f, s_f, m_h, v_f and m_f formulae
- [[orcaflex/source-summaries/Linewithfloats,Massperunitlength.md|Line with floats: Mass per unit length]] — m = mₗ + m_f/s_f
- [[orcaflex/source-summaries/Linewithfloats,Outer,innerandcontactdiameters.md|Line with floats: Diameters]] — OD from volume equating; ID unchanged; outer contact = d_f for clearance
- [[orcaflex/source-summaries/Linewithfloats,Addedmasscoefficients.md|Line with floats: Added mass coefficients]] — Normal Ca for homogeneous pipe + general; axial Ca formula
- [[orcaflex/source-summaries/Linewithfloats,Normaldragcoefficient.md|Line with floats: Normal drag coefficient]] — Full derivation: 10+ equations for homogeneous pipe and general categories
- [[orcaflex/source-summaries/Linewithfloats,Axialdragcoefficient.md|Line with floats: Axial drag coefficient]] — Full derivation: skin friction + form drag from float end annulus
- [[orcaflex/source-summaries/Linewithfloats,Stressdiametersandallowablestress.md|Line with floats: Stress diameters]] — Copied from base line type (load-bearing element)

##### Linetypes Core Data
- [[orcaflex/source-summaries/Linetypes,Addedmass,inertia,slamdata.md|Line types: Added mass, inertia, slam data]] — Added mass, inertia and slam coefficient specification
- [[orcaflex/source-summaries/Linetypes,Coatingsliningsdata.md|Line types: Coatings/linings data]] — Coating and lining properties
- [[orcaflex/source-summaries/Linetypes,Contactdata.md|Line types: Contact data]] — Contact modelling parameters
- [[orcaflex/source-summaries/Linetypes,Dragliftdata.md|Line types: Drag/lift data]] — Drag and lift coefficient specification
- [[orcaflex/source-summaries/Linetypes,Drawing.md|Line types: Drawing]] — Line type drawing/visualisation parameters
- [[orcaflex/source-summaries/Linetypes,Equivalentlinedata.md|Line types: Equivalent line data]] — Equivalent line type specification
- [[orcaflex/source-summaries/Linetypes,Frictiondata.md|Line types: Friction data]] — Friction coefficient data for line-seabed interaction
- [[orcaflex/source-summaries/Linetypes,Geometry,massexpansiondata.md|Line types: Geometry, mass, expansion data]] — Geometry, mass, and thermal expansion parameters
- [[orcaflex/source-summaries/Linetypes,Limitsdata.md|Line types: Limits data]] — Operational limits specification
- [[orcaflex/source-summaries/Linetypes,Plasticitywizard.md|Line types: Plasticity wizard]] — Wizard for defining plasticity curves
- [[orcaflex/source-summaries/Linetypes,Propertiesreport.md|Line types: Properties report]] — Properties report content
- [[orcaflex/source-summaries/Linetypes,Stressdata.md|Line types: Stress data]] — Stress calculation parameters
- [[orcaflex/source-summaries/Linetypes,Structuraldampingdata.md|Line types: Structural damping data]] — Structural damping specification
- [[orcaflex/source-summaries/Linetypes,Structuredata.md|Line types: Structure data]] — Structural properties data form

#### 6D Buoys
- [[orcaflex/source-summaries/6Dbuoys.md|6D buoys]] — 6D buoy object overview: lumped buoy, spar buoy, towed fish types
- [[orcaflex/source-summaries/6Dbuoys,Commondata.md|6D buoys: Common data]] — Common data for all 6D buoy types: mass, volume, moments of inertia, position
- [[orcaflex/source-summaries/6Dbuoys,Lumpedbuoyproperties.md|6D buoys: Lumped buoy properties]] — Lumped buoy properties: geometry, drag, added mass, damping coefficients
- [[orcaflex/source-summaries/6Dbuoys,Lumpedbuoydrawing.md|6D buoys: Lumped buoy drawing]] — Drawing and wireframe visualisation for lumped buoys
- [[orcaflex/source-summaries/6Dbuoys,Sparbuoyandtowedfishproperties.md|6D buoys: Spar buoy/towed fish properties]] — Geometry, drag and slam properties for spar buoys and towed fish
- [[orcaflex/source-summaries/6Dbuoys,Sparbuoyandtowedfishaddedmassanddamping.md|6D buoys: Spar buoy/towed fish added mass and damping]] — Added mass and damping data for spar buoys and towed fish
- [[orcaflex/source-summaries/6Dbuoys,Sparbuoyandtowedfishdragslam.md|6D buoys: Spar buoy/towed fish drag & slam]] — Drag coefficients and slam force data for spar buoys and towed fish
- [[orcaflex/source-summaries/6Dbuoys,Sparbuoyandtowedfishdrawing.md|6D buoys: Spar buoy/towed fish drawing]] — Drawing options specific to spar buoys and towed fish
- [[orcaflex/source-summaries/6Dbuoys,Wings.md|6D buoys: Wings]] — Wing attachments for 6D buoys
- [[orcaflex/source-summaries/6Dbuoys,Wingdata.md|6D buoys: Wing data]] — Wing geometry and hydrodynamic coefficients
- [[orcaflex/source-summaries/6Dbuoys,Appliedloads.md|6D buoys: Applied loads]] — Applied force and moment loads on 6D buoys
- [[orcaflex/source-summaries/6Dbuoys,Morisonelements.md|6D buoys: Morison elements]] — Morison-type drag/inertia elements attached to 6D buoys
- [[orcaflex/source-summaries/6Dbuoys,Supports.md|6D buoys: Supports]] — Support connections for 6D buoys
- [[orcaflex/source-summaries/6Dbuoys,Propertiesreport.md|6D buoys: Properties report]] — Properties report content for 6D buoys
- [[orcaflex/source-summaries/6Dbuoys,Origindrawing.md|6D buoys: Origin drawing]] — Origin visualisation for 6D buoys
- [[orcaflex/source-summaries/6Dbuoys,Shadeddrawing.md|6D buoys: Shaded drawing]] — Shaded 3D graphics for 6D buoys
- [[orcaflex/source-summaries/6Dbuoys,Results.md|6D buoys: Results]] — Result variables for 6D buoy objects
- [[orcaflex/source-summaries/6Dbuoys,Hydrodynamicpropertiesofarectangularbox.md|6D buoys: Rectangular box hydrodynamics]] — Added mass and damping coefficients for a rectangular box
- [[orcaflex/source-summaries/6Dbuoys,Modellingasurface-piercingbuoy.md|6D buoys: Modelling a surface-piercing buoy]] — Guidance for modelling buoys that pierce the sea surface
- [[orcaflex/source-summaries/6Dbuoys,Otheruses.md|6D buoys: Other uses]] — Alternative applications of 6D buoy objects

#### Turbines
- [[orcaflex/source-summaries/Turbines.md|Turbines]] — Wind turbine object overview: aerodynamic and structural modelling
- [[orcaflex/source-summaries/Turbinedata.md|Turbine data]] — Turbine input data overview
- [[orcaflex/source-summaries/Turbinedata,BEMandUA.md|Turbine data: BEM and UA]] — Blade element momentum theory and unsteady aerodynamics options
- [[orcaflex/source-summaries/Turbinedata,Blades.md|Turbine data: Blades]] — Blade structural, aerodynamic, and geometric data
- [[orcaflex/source-summaries/Turbinedata,Bladeprofile.md|Turbine data: Blade profile]] — Blade profile (airfoil) specification along blade span
- [[orcaflex/source-summaries/Turbinedata,Hub.md|Turbine data: Hub]] — Hub properties: mass, inertia, nacelle connection
- [[orcaflex/source-summaries/Turbinedata,Tower.md|Turbine data: Tower]] — Tower structural properties and modelling
- [[orcaflex/source-summaries/Turbinedata,Generator.md|Turbine data: Generator]] — Generator model: torque-speed characteristics and control
- [[orcaflex/source-summaries/Turbinedata,Drawing.md|Turbine data: Drawing]] — Turbine visualisation and wireframe drawing options
- [[orcaflex/source-summaries/Turbinedata,Propertiesreport.md|Turbine data: Properties report]] — Properties report for turbine objects
- [[orcaflex/source-summaries/Turbineresults.md|Turbine results]] — Result variables for turbine objects
- [[orcaflex/source-summaries/Wingtypedata.md|Wing type data]] — Wing type specification for 6D buoy wings

#### Other Objects
- [[orcaflex/source-summaries/3Dbuoys.md|3D buoys]] — 3D buoy object overview
- [[orcaflex/source-summaries/3Dbuoys,Data.md|3D buoys: Data]] — 3D buoy input data specification
- [[orcaflex/source-summaries/3Dbuoys,Propertiesreport.md|3D buoys: Properties report]] — Properties report for 3D buoy objects
- [[orcaflex/source-summaries/3Dbuoys,Results.md|3D buoys: Results]] — Result variables for 3D buoy objects
- [[orcaflex/source-summaries/Winches.md|Winches]] — Winch object overview: drive, braking, pay-out
- [[orcaflex/source-summaries/Winches,Data.md|Winches: Data]] — Winch input data: drive unit, control, wire properties
- [[orcaflex/source-summaries/Winches,Driveunit.md|Winches: Drive unit]] — Winch drive unit specification
- [[orcaflex/source-summaries/Winches,Control.md|Winches: Control]] — Winch control modes and parameters
- [[orcaflex/source-summaries/Winches,Wireproperties.md|Winches: Wire properties]] — Wire stiffness, mass, and breaking load for winches
- [[orcaflex/source-summaries/Winches,Results.md|Winches: Results]] — Result variables for winch objects
- [[orcaflex/source-summaries/Links.md|Links]] — Link object: rigid connection between two points
- [[orcaflex/source-summaries/Links,Data.md|Links: Data]] — Link input data: connection points, stiffness
- [[orcaflex/source-summaries/Links,Results.md|Links: Results]] — Result variables for link objects
- [[orcaflex/source-summaries/Supports,Data.md|Supports: Data]] — Support input data specification
- [[orcaflex/source-summaries/Support,Modelling.md|Support modelling]] — Support modelling
- [[orcaflex/source-summaries/Support,Supporttypedata.md|Support type data]] — Support type data
- [[orcaflex/source-summaries/Morisonelements.md|Morison elements]] — Morison-type drag/inertia elements on vessels and 6D buoys
- [[orcaflex/source-summaries/Compoundobjectpropertiesreport.md|Compound object properties report]] — Combined properties report spanning multiple objects
- [[orcaflex/source-summaries/Moveselectedobjectswizard.md|Move selected objects wizard]] — Tool to reposition selected objects in the model

#### Shapes
- [[orcaflex/source-summaries/Shapes.md|Shapes]] — Elastic solid shape object overview: blocks, cylinders, curved plates, planes
- [[orcaflex/source-summaries/Shapes,Data.md|Shapes: Data]] — Shape input data: geometry, mass, stiffness, contact properties
- [[orcaflex/source-summaries/Shapes,Blocks.md|Shapes: Blocks]] — Rectangular block shape specification
- [[orcaflex/source-summaries/Shapes,Cylinders.md|Shapes: Cylinders]] — Cylindrical shape specification
- [[orcaflex/source-summaries/Shapes,Curvedplates.md|Shapes: Curved plates]] — Curved plate shape specification
- [[orcaflex/source-summaries/Shapes,Planes.md|Shapes: Planes]] — Flat plane shape specification
- [[orcaflex/source-summaries/Shapes,Labels.md|Shapes: Labels]] — Label annotation shapes
- [[orcaflex/source-summaries/Shapes,Wireframe.md|Shapes: Wire frame]] — Wire frame drawing for shapes
- [[orcaflex/source-summaries/Shapes,Drawing.md|Shapes: Drawing]] — Drawing and visualisation options for shapes
- [[orcaflex/source-summaries/Shapes,Results.md|Shapes: Results]] — Result variables for shape objects

#### Attachments
- [[orcaflex/source-summaries/Attachmenttypes.md|Attachment types]] — Attachment type system overview: clumps, drag chains, flex joints, stiffeners
- [[orcaflex/source-summaries/Attachments,Clumps.md|Attachments: Clumps]] — Clump weight attachment: mass, volume, drag coefficients
- [[orcaflex/source-summaries/Attachments,Clumptypepropertiesreport.md|Attachments: Clump type properties report]] — Properties report for clump weight types
- [[orcaflex/source-summaries/Attachments,Dragchains.md|Attachments: Drag chains]] — Drag chain attachment: properties and modelling
- [[orcaflex/source-summaries/Attachments,Dragchaintypepropertiesreport.md|Attachments: Drag chain type properties report]] — Properties report for drag chain types
- [[orcaflex/source-summaries/Attachments,Flexjoints.md|Attachments: Flex joints]] — Flex joint attachment: stiffness properties
- [[orcaflex/source-summaries/Attachments,Stiffeners.md|Attachments: Stiffeners]] — Bend stiffener attachment: stiffness and geometry
- [[orcaflex/source-summaries/Dragchainresults.md|Drag chain results]] — Result variables for drag chain attachments
- [[orcaflex/source-summaries/Flexjointresults.md|Flex joint results]] — Result variables for flex joint attachments

#### Constraints
- [[orcaflex/source-summaries/Constraints.md|Constraints]] — Constraint object overview: fixing degrees of freedom between objects
- [[orcaflex/source-summaries/Constraints,Commondata.md|Constraints: Common data]] — Common data for all constraint types
- [[orcaflex/source-summaries/Constraints,CalculatedDOFs.md|Constraints: Calculated DOFs]] — Calculated degree of freedom constraint specification
- [[orcaflex/source-summaries/Constraints,Imposedmotion.md|Constraints: Imposed motion]] — Imposed motion constraint: prescribed displacement time histories
- [[orcaflex/source-summaries/Constraints,Externallycalculatedimposedmotion.md|Constraints: Ext. calculated imposed motion]] — External function-driven imposed motion constraints
- [[orcaflex/source-summaries/Constraints,Curvilinearcoordinates.md|Constraints: Curvilinear coordinates]] — Curvilinear coordinate constraint for curved paths
- [[orcaflex/source-summaries/Constraints,Curvilinearexamples.md|Constraints: Curvilinear examples]] — Worked examples of curvilinear coordinate constraints
- [[orcaflex/source-summaries/Constraints,Stiffnessanddamping.md|Constraints: Stiffness and damping]] — Stiffness and damping specification for constraints
- [[orcaflex/source-summaries/Constraints,Solutionmethod.md|Constraints: Solution method]] — Solution methods for constraint equations
- [[orcaflex/source-summaries/Constraints,Drawing.md|Constraints: Drawing]] — Constraint visualisation and drawing options
- [[orcaflex/source-summaries/Constraints,Propertiesreport.md|Constraints: Properties report]] — Properties report content for constraints
- [[orcaflex/source-summaries/Constraints,Results.md|Constraints: Results]] — Result variables for constraint objects

#### Fatigue Analysis
- [[orcaflex/source-summaries/Fatigueanalysis,Introduction.md|Fatigue analysis: Introduction]] — Fatigue analysis overview: rainflow, spectral, SHEAR7, regular wave methods
- [[orcaflex/source-summaries/Fatigueanalysis,Data.md|Fatigue analysis: Data]] — Fatigue analysis input data: method selection, safety factors, S-N/T-N curves
- [[orcaflex/source-summaries/Fatigueanalysis,Analysisdata.md|Fatigue analysis: Analysis data]] — Analysis-specific data for each fatigue method
- [[orcaflex/source-summaries/Fatigueanalysis,Componentsdata.md|Fatigue analysis: Components data]] — Stress components specification for fatigue calculations
- [[orcaflex/source-summaries/Fatigueanalysis,Fatiguepoints.md|Fatigue analysis: Fatigue points]] — Fatigue evaluation point specification along lines
- [[orcaflex/source-summaries/Fatigueanalysis,Loadcasesdataforrainflowanalysis.md|Fatigue analysis: Load cases for rainflow]] — Load case specification for rainflow fatigue analysis
- [[orcaflex/source-summaries/Fatigueanalysis,Loadcasesdataforregularanalysis.md|Fatigue analysis: Load cases for regular]] — Load case specification for regular wave fatigue analysis
- [[orcaflex/source-summaries/Fatigueanalysis,Loadcasesdataforspectralanalysis.md|Fatigue analysis: Load cases for spectral]] — Load case specification for spectral fatigue analysis
- [[orcaflex/source-summaries/Fatigueanalysis,LoadcasesdataforSHEAR7.md|Fatigue analysis: Load cases for SHEAR7]] — Load case specification for SHEAR7 fatigue analysis
- [[orcaflex/source-summaries/Fatigueanalysis,S-NandT-Ncurves.md|Fatigue analysis: S-N and T-N curves]] — S-N curve and T-N curve specification and standard curves
- [[orcaflex/source-summaries/Fatigueanalysis,Howdamageiscalculated.md|Fatigue analysis: How damage is calculated]] — Damage calculation formulae: Palmgren-Miner summation
- [[orcaflex/source-summaries/Fatigueanalysis,Integrationparameters.md|Fatigue analysis: Integration parameters]] — Integration parameters for fatigue damage calculation
- [[orcaflex/source-summaries/Fatigueanalysis,Resultsfordamagebasedmethods.md|Fatigue analysis: Results for damage methods]] — Results output for damage-based fatigue methods
- [[orcaflex/source-summaries/Fatigueanalysis,Resultsforhistogramcollation.md|Fatigue analysis: Results for histogram]] — Results output for histogram collation fatigue
- [[orcaflex/source-summaries/Fatigueanalysis,Automation.md|Fatigue analysis: Automation]] — Automating fatigue analyses via batch scripts or Python
- [[orcaflex/source-summaries/Fatigueanalysis,Commands.md|Fatigue analysis: Commands]] — Command reference for fatigue analysis automation

#### VIV Analysis
- [[orcaflex/source-summaries/VIVanalysis.md|VIV analysis]] — Vortex-induced vibration analysis overview: time domain VIV models
- [[orcaflex/source-summaries/VIVdrawing.md|VIV drawing]] — VIV drawing page for time domain VIV models
- [[orcaflex/source-summaries/Wakeoscillatormodels.md|Wake oscillator models]] — Wake oscillator VIV model family overview
- [[orcaflex/source-summaries/IwanandBlevinswakeoscillatormodel.md|Iwan and Blevins wake oscillator]] — Iwan and Blevins wake oscillator VIV model
- [[orcaflex/source-summaries/Milanwakeoscillatormodel.md|Milan wake oscillator]] — Milan wake oscillator VIV model
- [[orcaflex/source-summaries/Vortextrackingmodels.md|Vortex tracking models]] — Vortex tracking VIV model family overview
- [[orcaflex/source-summaries/Vortextracking(1)model.md|Vortex tracking (1) model]] — Vortex tracking model variant 1
- [[orcaflex/source-summaries/Vortextracking(2)model.md|Vortex tracking (2) model]] — Vortex tracking model variant 2
- [[orcaflex/source-summaries/Vortextrackingmodels,Dataandresults.md|Vortex tracking: Data and results]] — Data and results for vortex tracking models
- [[orcaflex/source-summaries/SHEAR7.md|SHEAR7]] — SHEAR7 VIV analysis program integration
- [[orcaflex/source-summaries/SHEAR7datafile.md|SHEAR7 data file]] — SHEAR7 data file format and specification
- [[orcaflex/source-summaries/SHEAR7modesfile.md|SHEAR7 modes file]] — SHEAR7 modes file format
- [[orcaflex/source-summaries/VIVA.md|VIVA]] — VIVA VIV analysis program integration
- [[orcaflex/source-summaries/VIVAdata.md|VIVA data]] — VIVA input data specification
- [[orcaflex/source-summaries/VIVAmodesfiles.md|VIVA modes files]] — VIVA modes file format
- [[orcaflex/source-summaries/VIVAresults.md|VIVA results]] — VIVA analysis results output

#### Code Checks
- [[orcaflex/source-summaries/Codechecks.md|Code checks]] — Code check system overview for line design verification
- [[orcaflex/source-summaries/Codechecks,APIRP2RD.md|Code checks: API RP 2RD]] — API RP 2RD code check standard for flexible risers
- [[orcaflex/source-summaries/Codechecks,APISTD2RD.md|Code checks: API STD 2RD]] — API STD 2RD code check standard
- [[orcaflex/source-summaries/Codechecks,APIRP1111.md|Code checks: API RP 1111]] — API RP 1111 code check standard for pipelines
- [[orcaflex/source-summaries/Codechecks,DNVSTF101.md|Code checks: DNV ST F101]] — DNV ST F101 code check standard for submarine pipelines
- [[orcaflex/source-summaries/Codechecks,DNVOSF201.md|Code checks: DNV OS F201]] — DNV OS F201 code check standard for dynamic risers
- [[orcaflex/source-summaries/Codechecks,DNVfunctionalload.md|Code checks: DNV functional load]] — DNV functional load specification for code checks
- [[orcaflex/source-summaries/Codechecks,PD8010.md|Code checks: PD 8010]] — PD 8010 code check standard for pipelines
- [[orcaflex/source-summaries/Codechecks,Propertiesreport.md|Code checks: Properties report]] — Properties report content for code checks

#### Modal Analysis
- [[orcaflex/source-summaries/Modalanalysis,Dataandresults.md|Modal analysis: Data and results]] — Modal analysis input data and result output
- [[orcaflex/source-summaries/Modalanalysis,Theory.md|Modal analysis: Theory]] — Modal analysis theory: eigenvalue problem, mode shapes, natural frequencies

#### Importing Hydrodynamic Data
- [[orcaflex/source-summaries/Importinghydrodynamicdata.md|Importing hydrodynamic data]] — Overview of importing hydrodynamic data from diffraction analysis programs
- [[orcaflex/source-summaries/Importinghydrodynamicdata,OrcaWave.md|Importing HD data: OrcaWave]] — Importing from OrcaWave diffraction analysis
- [[orcaflex/source-summaries/Importinghydrodynamicdata,WAMIT.md|Importing HD data: WAMIT]] — Importing from WAMIT diffraction analysis
- [[orcaflex/source-summaries/Importinghydrodynamicdata,AQWA.md|Importing HD data: AQWA]] — Importing from AQWA diffraction analysis
- [[orcaflex/source-summaries/Importinghydrodynamicdata,Hydrostar.md|Importing HD data: Hydrostar]] — Importing from Hydrostar diffraction analysis
- [[orcaflex/source-summaries/Importinghydrodynamicdata,WADAM.md|Importing HD data: WADAM]] — Importing from WADAM diffraction analysis
- [[orcaflex/source-summaries/Importinghydrodynamicdata,MOSES.md|Importing HD data: MOSES]] — Importing from MOSES diffraction analysis
- [[orcaflex/source-summaries/Importinghydrodynamicdata,Generictextfiles.md|Importing HD data: Generic text files]] — Generic text file format for importing hydrodynamic data
- [[orcaflex/source-summaries/Importinghydrodynamicdata,RAOtableheaders.md|Importing HD data: RAO table headers]] — RAO table header format specification for imports

#### Files & Data Management
- [[orcaflex/source-summaries/Datafiles.md|Data files]] — OrcaFlex data file (.dat) format and structure
- [[orcaflex/source-summaries/Simulationfiles.md|Simulation files]] — Simulation file (.sim) format: logging configuration and output
- [[orcaflex/source-summaries/Textdatafiles.md|Text data files]] — Human-readable text data file format for model exchange
- [[orcaflex/source-summaries/Textdatafiles,Automatinggeneration.md|Text data files: Automating generation]] — Programmatic generation of text data files
- [[orcaflex/source-summaries/Textdatafiles,Examplesofsettingdata.md|Text data files: Examples]] — Examples of setting data via text data files
- [[orcaflex/source-summaries/Logfiles.md|Log files]] — OrcaFlex log file format and content
- [[orcaflex/source-summaries/Relativepaths.md|Relative paths]] — Relative path handling for external file references

#### Libraries
- [[orcaflex/source-summaries/Libraries.md|Libraries]] — Library system for sharing line types, vessel types, and other data
- [[orcaflex/source-summaries/Buildingalibrary.md|Building a library]] — Creating and populating libraries
- [[orcaflex/source-summaries/Usinglibraries.md|Using libraries]] — Accessing and applying library items in models

#### Automation & Scripting
- [[orcaflex/source-summaries/Automation,Introduction.md|Automation: Introduction]] — Automation overview: batch processing, Python, external functions
- [[orcaflex/source-summaries/Automation,Batchprocessing.md|Automation: Batch processing]] — Batch processing framework for running multiple analyses
- [[orcaflex/source-summaries/Batchscript,Introduction.md|Batch script: Introduction]] — Batch script language overview
- [[orcaflex/source-summaries/Batchscript,Scriptsyntax.md|Batch script: Script syntax]] — Batch script language syntax reference
- [[orcaflex/source-summaries/Batchscript,Scriptcommands.md|Batch script: Script commands]] — Complete command reference for batch scripting
- [[orcaflex/source-summaries/Batchscript,Obtainingdatanames.md|Batch script: Obtaining data names]] — How to discover data names for batch scripts
- [[orcaflex/source-summaries/Batchscript,Automatingscriptgeneration.md|Batch script: Automating generation]] — Programmatic generation of batch scripts
- [[orcaflex/source-summaries/Batchscript,Examplesofsettingdata.md|Batch script: Examples of setting data]] — Worked examples of data setting in batch scripts
- [[orcaflex/source-summaries/Batchscript,Handlingscripterrors.md|Batch script: Handling script errors]] — Error handling and debugging for batch scripts
- [[orcaflex/source-summaries/Externalfunctions.md|External functions]] — External function system for user-defined calculations
- [[orcaflex/source-summaries/Pythonappliedloads.md|Python applied loads]] — User-defined applied loads via Python external functions
- [[orcaflex/source-summaries/Pythonvariabledata.md|Python variable data]] — Python-based variable data sources

#### Post-Processing
- [[orcaflex/source-summaries/Post-processing,Introduction.md|Post-processing: Introduction]] — Post-processing system overview: automated result processing after simulation
- [[orcaflex/source-summaries/Post-processing,Instructionformat.md|Post-processing: Instruction format]] — Instruction file format and syntax
- [[orcaflex/source-summaries/Post-processing,Instructionswizard.md|Post-processing: Instructions wizard]] — Wizard for building post-processing instruction files
- [[orcaflex/source-summaries/Post-processing,Pre-definedcommands.md|Post-processing: Pre-defined commands]] — Built-in post-processing commands reference
- [[orcaflex/source-summaries/Post-processing,Basiccommands.md|Post-processing: Basic commands]] — Basic post-processing commands: arithmetic, logic, flow control
- [[orcaflex/source-summaries/Post-processing,Datacommands.md|Post-processing: Data commands]] — Data manipulation commands for post-processing
- [[orcaflex/source-summaries/Post-processing,Timehistoryandrelatedcommands.md|Post-processing: Time history commands]] — Time history and related result processing commands
- [[orcaflex/source-summaries/Post-processing,Rangegraphcommands.md|Post-processing: Range graph commands]] — Range graph processing commands
- [[orcaflex/source-summaries/Post-processing,Frequencydomaincommands.md|Post-processing: Frequency domain commands]] — Frequency-domain processing commands
- [[orcaflex/source-summaries/Post-processing,Spectralcommands.md|Post-processing: Spectral commands]] — Spectral density processing commands
- [[orcaflex/source-summaries/Post-processing,Duplicateinstructions.md|Post-processing: Duplicate instructions]] — Duplicating and reusing post-processing instructions
- [[orcaflex/source-summaries/Post-processing,OrcaFlexspreadsheet.md|Post-processing: OrcaFlex spreadsheet]] — OrcaFlex spreadsheet integration for post-processing

## OrcFxAPI — Developer Reference

### Overview
- [[orcfxapi/_overview.md|OrcFxAPI Overview]] — What the API covers, language bindings, navigation hub

### Entities (Cross-Language Objects)
- [[orcfxapi/entities/Model.md|Model]] — Top-level simulation container (TOrcFxAPIHandle / Model / ofxModel)
- [[orcfxapi/entities/OrcaFlexObject.md|OrcaFlexObject]] — Base type for all objects: data access, type enumeration, results extraction

### Concepts (API Theory & Workflows)
- [[orcfxapi/concepts/error-handling.md|Error Handling]] — Status codes, error strings, exception propagation in Python/MATLAB
- [[orcfxapi/concepts/thread-safety.md|Thread Safety]] — Thread affinity model, model transfer, COM initialization
- [[orcfxapi/concepts/model-building.md|Model Building]] — Programmatic model construction, loading vs from-scratch, data assignment
- [[orcfxapi/concepts/model-states.md|Model States]] — State machine: reset → statics → dynamics → stopped
- [[orcfxapi/concepts/time-history-extraction.md|Time History Extraction]] — Post-processing workflow, ObjectExtra, bulk extraction
- [[orcfxapi/concepts/external-function-life-cycle.md|External Function Life Cycle]] — Call sequence: Initialise → Calculate → Finalise, restart mechanics
- [[orcfxapi/concepts/python-external-functions.md|Python External Functions]] — Class-based system, ExternalFunctionInfo, state storage
- [[orcfxapi/concepts/native-external-functions.md|Native External Functions]] — C/C++ DLL callback system, TExtFnInfo, state management
- [[orcfxapi/concepts/external-function-results.md|External Function Results]] — Custom result registration, logging, and derivation

### C API Functions

**268 functions** organized by functional family:

#### Model Lifecycle (11)
- [[orcfxapi/c-api/C_ClearModel.md|C_ClearModel]] — Reset model data to default state
- [[orcfxapi/c-api/C_CreateClone.md|C_CreateClone]] — Create clone of model
- [[orcfxapi/c-api/C_CreateClone2.md|C_CreateClone2]] — Create clone with options
- [[orcfxapi/c-api/C_CreateClone3.md|C_CreateClone3]] — Create clone with all options
- [[orcfxapi/c-api/C_CreateModel.md|C_CreateModel]] — Create new model object
- [[orcfxapi/c-api/C_CreateModel2.md|C_CreateModel2]] — Create model with options
- [[orcfxapi/c-api/C_DestroyModel.md|C_DestroyModel]] — Destroy model and free resources
- [[orcfxapi/c-api/C_ExchangeObjects.md|C_ExchangeObjects]] — Swap two objects' data
- [[orcfxapi/c-api/C_NewModel.md|C_NewModel]] — Reset to empty model
- [[orcfxapi/c-api/C_ResetModel.md|C_ResetModel]] — Reset model to defaults

#### Object Management (4)
- [[orcfxapi/c-api/C_CreateObject.md|C_CreateObject]] — Create object of given type
- [[orcfxapi/c-api/C_DestroyObject.md|C_DestroyObject]] — Destroy object
- [[orcfxapi/c-api/C_EnumerateObjects.md|C_EnumerateObjects]] — Enumerate objects in model
- [[orcfxapi/c-api/C_ObjectCalled.md|C_ObjectCalled]] — Find object by name

#### Simulation & Statics (8)
- [[orcfxapi/c-api/C_CalculateStatics.md|C_CalculateStatics]] — Run static analysis
- [[orcfxapi/c-api/C_ExtendSimulation.md|C_ExtendSimulation]] — Extend simulation duration
- [[orcfxapi/c-api/C_PauseSimulation.md|C_PauseSimulation]] — Pause running simulation
- [[orcfxapi/c-api/C_RunSimulation.md|C_RunSimulation]] — Run dynamic simulation
- [[orcfxapi/c-api/C_RunSimulation2.md|C_RunSimulation2]] — Run simulation with options
- [[orcfxapi/c-api/C_UseCalculatedPositionsForStatics.md|C_UseCalculatedPositionsForStatics]] — Control statics position reuse
- [[orcfxapi/c-api/C_UseStaticLineEndOrientations.md|C_UseStaticLineEndOrientations]] — Control line end orientations
- [[orcfxapi/c-api/C_UseVirtualLogging.md|C_UseVirtualLogging]] — Enable virtual logging

#### Data Access — Get (99)
- [[orcfxapi/c-api/C_GetDataDouble.md|C_GetDataDouble]] — Get double-precision data value
- [[orcfxapi/c-api/C_GetDataInteger.md|C_GetDataInteger]] — Get integer data value
- [[orcfxapi/c-api/C_GetDataString.md|C_GetDataString]] — Get string data value
- [[orcfxapi/c-api/C_GetTimeHistory.md|C_GetTimeHistory]] — Get single time history
- [[orcfxapi/c-api/C_GetTimeHistory2.md|C_GetTimeHistory2]] — Get time history with options
- [[orcfxapi/c-api/C_GetTimeHistoryCollated.md|C_GetTimeHistoryCollated]] — Get collated time history
- [[orcfxapi/c-api/C_GetMultipleTimeHistories.md|C_GetMultipleTimeHistories]] — Get multiple time histories
- [[orcfxapi/c-api/C_GetMultipleTimeHistoriesCollated.md|C_GetMultipleTimeHistoriesCollated]] — Get collated multiple time histories
- [[orcfxapi/c-api/C_GetRangeGraph.md|C_GetRangeGraph]] — Get range graph data
- [[orcfxapi/c-api/C_GetRangeGraph2.md|C_GetRangeGraph2]] — Get range graph with options
- [[orcfxapi/c-api/C_GetRangeGraph3.md|C_GetRangeGraph3]] — Get range graph v3
- [[orcfxapi/c-api/C_GetRangeGraph4.md|C_GetRangeGraph4]] — Get range graph v4
- [[orcfxapi/c-api/C_GetRangeGraphCollated.md|C_GetRangeGraphCollated]] — Get collated range graph
- [[orcfxapi/c-api/C_GetStaticResult.md|C_GetStaticResult]] — Get static result
- [[orcfxapi/c-api/C_GetStaticResult2.md|C_GetStaticResult2]] — Get static result v2
- [[orcfxapi/c-api/C_GetFrequencyDomainResults.md|C_GetFrequencyDomainResults]] — Get frequency domain results
- [[orcfxapi/c-api/C_GetFrequencyDomainMPM.md|C_GetFrequencyDomainMPM]] — Get frequency domain MPM
- [[orcfxapi/c-api/C_GetFrequencyDomainProcessComponents.md|C_GetFrequencyDomainProcessComponents]] — Get process components
- [[orcfxapi/c-api/C_GetWaveComponents.md|C_GetWaveComponents]] — Get wave components
- [[orcfxapi/c-api/C_GetWindComponents.md|C_GetWindComponents]] — Get wind velocity at point
- [[orcfxapi/c-api/C_GetModelState.md|C_GetModelState]] — Get current model state
- [[orcfxapi/c-api/C_GetSimulationComplete.md|C_GetSimulationComplete]] — Check if simulation done
- [[orcfxapi/c-api/C_GetLastErrorString.md|C_GetLastErrorString]] — Get last error message
- [[orcfxapi/c-api/C_GetDLLVersion.md|C_GetDLLVersion]] — Get DLL version info
- *... and 75 more Get* functions (see full catalog in c-api/)*

#### Data Access — Set (15)
- [[orcfxapi/c-api/C_SetDataDouble.md|C_SetDataDouble]] — Set double data value
- [[orcfxapi/c-api/C_SetDataInteger.md|C_SetDataInteger]] — Set integer data value
- [[orcfxapi/c-api/C_SetDataString.md|C_SetDataString]] — Set string data value
- [[orcfxapi/c-api/C_SetDataRowCount.md|C_SetDataRowCount]] — Set data row count
- [[orcfxapi/c-api/C_SetLibraryPolicy.md|C_SetLibraryPolicy]] — Set library data policy
- [[orcfxapi/c-api/C_SetProgressHandler.md|C_SetProgressHandler]] — Set progress callback
- [[orcfxapi/c-api/C_SetTag.md|C_SetTag]] — Set tag value
- [[orcfxapi/c-api/C_SetNamedValue.md|C_SetNamedValue]] — Set named value on object
- [[orcfxapi/c-api/C_SetSimulationDrawTime.md|C_SetSimulationDrawTime]] — Set draw time for simulation
- *... and 6 more Set* functions*

#### Data Management (8)
- [[orcfxapi/c-api/C_BeginDataChange.md|C_BeginDataChange]] — Begin batch data change
- [[orcfxapi/c-api/C_EndDataChange.md|C_EndDataChange]] — End batch data change
- [[orcfxapi/c-api/C_DeleteDataRow.md|C_DeleteDataRow]] — Delete data row
- [[orcfxapi/c-api/C_InsertDataRow.md|C_InsertDataRow]] — Insert data row
- [[orcfxapi/c-api/C_DataRequiresIndex.md|C_DataRequiresIndex]] — Check if data needs index
- [[orcfxapi/c-api/C_PerformDataAction.md|C_PerformDataAction]] — Perform data action
- [[orcfxapi/c-api/C_ClearTags.md|C_ClearTags]] — Clear all tags
- [[orcfxapi/c-api/C_DeleteTag.md|C_DeleteTag]] — Delete specific tag

#### File I/O — Load (12)
- [[orcfxapi/c-api/C_LoadData.md|C_LoadData]] — Load data file
- [[orcfxapi/c-api/C_LoadDataMem.md|C_LoadDataMem]] — Load data from memory
- [[orcfxapi/c-api/C_LoadSimulation.md|C_LoadSimulation]] — Load simulation file
- [[orcfxapi/c-api/C_LoadSimulationMem.md|C_LoadSimulationMem]] — Load simulation from memory
- [[orcfxapi/c-api/C_LoadDiffractionData.md|C_LoadDiffractionData]] — Load diffraction data
- [[orcfxapi/c-api/C_LoadDiffractionResults.md|C_LoadDiffractionResults]] — Load diffraction results
- [[orcfxapi/c-api/C_LoadFatigue.md|C_LoadFatigue]] — Load fatigue data
- [[orcfxapi/c-api/C_LoadWaveScatter.md|C_LoadWaveScatter]] — Load wave scatter data
- *... and 4 more Load*Mem variants*

#### File I/O — Save (26)
- [[orcfxapi/c-api/C_SaveData.md|C_SaveData]] — Save data to file
- [[orcfxapi/c-api/C_SaveDataMem.md|C_SaveDataMem]] — Save data to memory
- [[orcfxapi/c-api/C_SaveSimulation.md|C_SaveSimulation]] — Save simulation
- [[orcfxapi/c-api/C_SaveSimulationMem.md|C_SaveSimulationMem]] — Save simulation to memory
- [[orcfxapi/c-api/C_SaveSpreadsheet.md|C_SaveSpreadsheet]] — Save spreadsheet data
- [[orcfxapi/c-api/C_SaveSpreadsheetMem.md|C_SaveSpreadsheetMem]] — Save spreadsheet to memory
- [[orcfxapi/c-api/C_SaveDiffractionData.md|C_SaveDiffractionData]] — Save diffraction data
- [[orcfxapi/c-api/C_SaveDiffractionMesh.md|C_SaveDiffractionMesh]] — Save diffraction mesh
- [[orcfxapi/c-api/C_SaveDiffractionResults.md|C_SaveDiffractionResults]] — Save diffraction results
- [[orcfxapi/c-api/C_SaveFatigue.md|C_SaveFatigue]] — Save fatigue data
- [[orcfxapi/c-api/C_SaveWaveScatter.md|C_SaveWaveScatter]] — Save wave scatter data
- [[orcfxapi/c-api/C_SaveWaveScatterAutomationFiles.md|C_SaveWaveScatterAutomationFiles]] — Save automation files
- [[orcfxapi/c-api/C_SaveModel3DViewBitmapToFile.md|C_SaveModel3DViewBitmapToFile]] — Save 3D view bitmap
- [[orcfxapi/c-api/C_SaveExternalProgramFile.md|C_SaveExternalProgramFile]] — Save external program file
- *... and 12 more Save* functions*

#### Calculations (11)
- [[orcfxapi/c-api/C_CalculateStatics.md|C_CalculateStatics]] — Run static analysis
- [[orcfxapi/c-api/C_CalculateDiffraction.md|C_CalculateDiffraction]] — Run diffraction analysis
- [[orcfxapi/c-api/C_CalculateFatigue.md|C_CalculateFatigue]] — Run fatigue analysis
- [[orcfxapi/c-api/C_CalculateMooringStiffness.md|C_CalculateMooringStiffness]] — Calculate mooring stiffness
- [[orcfxapi/c-api/C_CalculateTimeSeriesStatistics.md|C_CalculateTimeSeriesStatistics]] — Calculate time series stats
- [[orcfxapi/c-api/C_CalculateExtremeStatisticsExcessesOverThreshold.md|C_CalculateExtremeStatisticsExcessesOverThreshold]] — POT extreme analysis
- [[orcfxapi/c-api/C_CalculateLinkedStatisticsTimeSeriesStatistics.md|C_CalculateLinkedStatisticsTimeSeriesStatistics]] — Linked stats calc
- [[orcfxapi/c-api/C_CalculateRratio.md|C_CalculateRratio]] — Calculate R-ratio
- [[orcfxapi/c-api/C_AnalyseExtrema.md|C_AnalyseExtrema]] — Analyse extrema
- [[orcfxapi/c-api/C_SimulateToleranceIntervals.md|C_SimulateToleranceIntervals]] — Tolerance interval simulation
- [[orcfxapi/c-api/C_SolveEquation.md|C_SolveEquation]] — Solve nonlinear equation

#### Results & Analysis (16)
- [[orcfxapi/c-api/C_CreateTimeHistorySummary.md|C_CreateTimeHistorySummary]] — Create time history summary (deprecated)
- [[orcfxapi/c-api/C_CreateTimeHistorySummary2.md|C_CreateTimeHistorySummary2]] — Create time history summary
- [[orcfxapi/c-api/C_CreateCollatedResultsAdmin.md|C_CreateCollatedResultsAdmin]] — Create collated results admin
- [[orcfxapi/c-api/C_CreateCycleHistogramBins.md|C_CreateCycleHistogramBins]] — Create cycle histogram bins
- [[orcfxapi/c-api/C_CreateLocalExtrema.md|C_CreateLocalExtrema]] — Create local extrema
- [[orcfxapi/c-api/C_EnumerateVars.md|C_EnumerateVars]] — Enumerate variables (deprecated)
- [[orcfxapi/c-api/C_EnumerateVars2.md|C_EnumerateVars2]] — Enumerate variables
- [[orcfxapi/c-api/C_OpenExtremeStatistics.md|C_OpenExtremeStatistics]] — Open extreme statistics
- [[orcfxapi/c-api/C_CloseExtremeStatistics.md|C_CloseExtremeStatistics]] — Close extreme statistics
- [[orcfxapi/c-api/C_FitExtremeStatistics.md|C_FitExtremeStatistics]] — Fit extreme distribution
- [[orcfxapi/c-api/C_QueryExtremeStatistics.md|C_QueryExtremeStatistics]] — Query fitted results
- [[orcfxapi/c-api/C_OpenLinkedStatistics.md|C_OpenLinkedStatistics]] — Open linked statistics (deprecated)
- [[orcfxapi/c-api/C_OpenLinkedStatistics2.md|C_OpenLinkedStatistics2]] — Open linked statistics
- [[orcfxapi/c-api/C_QueryLinkedStatistics.md|C_QueryLinkedStatistics]] — Query linked statistics

#### Diffraction (17)
- [[orcfxapi/c-api/C_CreateDiffraction.md|C_CreateDiffraction]] — Create diffraction analysis
- [[orcfxapi/c-api/C_DestroyDiffraction.md|C_DestroyDiffraction]] — Destroy diffraction analysis
- [[orcfxapi/c-api/C_CalculateDiffraction.md|C_CalculateDiffraction]] — Run diffraction calculation
- [[orcfxapi/c-api/C_ClearDiffraction.md|C_ClearDiffraction]] — Clear diffraction data
- [[orcfxapi/c-api/C_ResetDiffraction.md|C_ResetDiffraction]] — Reset diffraction to defaults
- [[orcfxapi/c-api/C_NewDiffraction.md|C_NewDiffraction]] — New diffraction with model type
- [[orcfxapi/c-api/C_LoadDiffractionData.md|C_LoadDiffractionData]] — Load diffraction data file
- [[orcfxapi/c-api/C_LoadDiffractionResults.md|C_LoadDiffractionResults]] — Load diffraction results
- [[orcfxapi/c-api/C_SaveDiffractionData.md|C_SaveDiffractionData]] — Save diffraction data
- [[orcfxapi/c-api/C_SaveDiffractionMesh.md|C_SaveDiffractionMesh]] — Save diffraction mesh
- [[orcfxapi/c-api/C_SaveDiffractionResults.md|C_SaveDiffractionResults]] — Save diffraction results
- [[orcfxapi/c-api/C_SaveSymmetrisedDiffractionBodyMesh.md|C_SaveSymmetrisedDiffractionBodyMesh]] — Save symmetrised mesh
- [[orcfxapi/c-api/C_TranslateDiffractionOutput.md|C_TranslateDiffractionOutput]] — Translate diffraction text output
- [[orcfxapi/c-api/C_SetDiffractionProgressHandler.md|C_SetDiffractionProgressHandler]] — Set diffraction progress callback
- *... and 3 more diffraction Load/Save*Mem variants*

#### Fatigue (7)
- [[orcfxapi/c-api/C_CreateFatigue.md|C_CreateFatigue]] — Create fatigue analysis
- [[orcfxapi/c-api/C_DestroyFatigue.md|C_DestroyFatigue]] — Destroy fatigue analysis
- [[orcfxapi/c-api/C_CalculateFatigue.md|C_CalculateFatigue]] — Run fatigue calculation
- [[orcfxapi/c-api/C_LoadFatigue.md|C_LoadFatigue]] — Load fatigue data
- [[orcfxapi/c-api/C_LoadFatigueMem.md|C_LoadFatigueMem]] — Load fatigue from memory
- [[orcfxapi/c-api/C_SaveFatigue.md|C_SaveFatigue]] — Save fatigue data
- [[orcfxapi/c-api/C_SaveFatigueMem.md|C_SaveFatigueMem]] — Save fatigue to memory

#### Wave Scatter (7)
- [[orcfxapi/c-api/C_CreateWaveScatter.md|C_CreateWaveScatter]] — Create wave scatter analysis
- [[orcfxapi/c-api/C_DestroyWaveScatter.md|C_DestroyWaveScatter]] — Destroy wave scatter
- [[orcfxapi/c-api/C_LoadWaveScatter.md|C_LoadWaveScatter]] — Load wave scatter data
- [[orcfxapi/c-api/C_SaveWaveScatter.md|C_SaveWaveScatter]] — Save wave scatter data
- [[orcfxapi/c-api/C_SaveWaveScatterAutomationFiles.md|C_SaveWaveScatterAutomationFiles]] — Save automation files

#### Modes (2)
- [[orcfxapi/c-api/C_CreateModes.md|C_CreateModes]] — Create modal analysis
- [[orcfxapi/c-api/C_DestroyModes.md|C_DestroyModes]] — Destroy modal analysis

#### Drawing & Graphics (18)
- [[orcfxapi/c-api/C_CreateModel3DViewBitmap.md|C_CreateModel3DViewBitmap]] — Create 3D view bitmap
- [[orcfxapi/c-api/C_CreateBitmapCanvas.md|C_CreateBitmapCanvas]] — Create bitmap canvas
- [[orcfxapi/c-api/C_CreateBitmapCanvasClone.md|C_CreateBitmapCanvasClone]] — Clone bitmap canvas
- [[orcfxapi/c-api/C_DestroyBitmapCanvas.md|C_DestroyBitmapCanvas]] — Destroy bitmap canvas
- [[orcfxapi/c-api/C_DrawModel3DViewToBitmapCanvas.md|C_DrawModel3DViewToBitmapCanvas]] — Draw 3D to canvas
- [[orcfxapi/c-api/C_AVIFileInitialise.md|C_AVIFileInitialise]] — Start AVI recording
- [[orcfxapi/c-api/C_AVIFileAddBitmap.md|C_AVIFileAddBitmap]] — Add frame to AVI
- [[orcfxapi/c-api/C_AVIFileFinalise.md|C_AVIFileFinalise]] — Finalise AVI file
- [[orcfxapi/c-api/C_CreateViewFilter.md|C_CreateViewFilter]] — Create view filter
- [[orcfxapi/c-api/C_DestroyViewFilter.md|C_DestroyViewFilter]] — Destroy view filter
- [[orcfxapi/c-api/C_ViewFilterAddItem.md|C_ViewFilterAddItem]] — Add item to view filter
- [[orcfxapi/c-api/C_AssignWireFrameFromPanelMesh.md|C_AssignWireFrameFromPanelMesh]] — Assign wire frame from panel mesh
- [[orcfxapi/c-api/C_SaveModel3DViewBitmapToFile.md|C_SaveModel3DViewBitmapToFile]] — Save 3D bitmap to file
- [[orcfxapi/c-api/C_SaveModel3DViewBitmapMem.md|C_SaveModel3DViewBitmapMem]] — Save 3D bitmap to memory
- [[orcfxapi/c-api/C_SaveModel3DViewMetafileToFile.md|C_SaveModel3DViewMetafileToFile]] — Save metafile
- [[orcfxapi/c-api/C_SaveModel3DViewMetafileMem.md|C_SaveModel3DViewMetafileMem]] — Save metafile to memory
- [[orcfxapi/c-api/C_SetSimulationDrawTime.md|C_SetSimulationDrawTime]] — Set simulation draw time
- [[orcfxapi/c-api/C_SetSimulationDrawFrequencyDomainSolveType.md|C_SetSimulationDrawFrequencyDomainSolveType]] — Set FD draw type

#### Groups & Hierarchy (7)
- [[orcfxapi/c-api/C_GroupGetFirstChild.md|C_GroupGetFirstChild]] — Get first child group
- [[orcfxapi/c-api/C_GroupGetNextSibling.md|C_GroupGetNextSibling]] — Get next sibling
- [[orcfxapi/c-api/C_GroupGetParent.md|C_GroupGetParent]] — Get parent group
- [[orcfxapi/c-api/C_GroupGetPrevSibling.md|C_GroupGetPrevSibling]] — Get previous sibling
- [[orcfxapi/c-api/C_GroupMoveAfter.md|C_GroupMoveAfter]] — Move group after another
- [[orcfxapi/c-api/C_GroupMoveBefore.md|C_GroupMoveBefore]] — Move group before another
- [[orcfxapi/c-api/C_GroupSetParent.md|C_GroupSetParent]] — Set parent group

#### Threading & Logging (7)
- [[orcfxapi/c-api/C_AttachToThread.md|C_AttachToThread]] — Attach calling thread
- [[orcfxapi/c-api/C_DetachFromThread.md|C_DetachFromThread]] — Detach calling thread
- [[orcfxapi/c-api/C_DefaultInMemoryLogging.md|C_DefaultInMemoryLogging]] — Default logging config
- [[orcfxapi/c-api/C_DisableInMemoryLogging.md|C_DisableInMemoryLogging]] — Disable in-memory logging
- [[orcfxapi/c-api/C_ForceInMemoryLogging.md|C_ForceInMemoryLogging]] — Force in-memory logging
- [[orcfxapi/c-api/C_ModuleEnabled.md|C_ModuleEnabled]] — Check if module available
- [[orcfxapi/c-api/C_DisableModule.md|C_DisableModule]] — Disable module (deprecated)

#### Library & External (8)
- [[orcfxapi/c-api/C_FinaliseLibrary.md|C_FinaliseLibrary]] — Finalise data library
- [[orcfxapi/c-api/C_SetLibraryPolicy.md|C_SetLibraryPolicy]] — Set library policy
- [[orcfxapi/c-api/C_ExecutePostCalculationActions.md|C_ExecutePostCalculationActions]] — Run post-calculation actions
- [[orcfxapi/c-api/C_ExternalFunctionPrint.md|C_ExternalFunctionPrint]] — Print from external function
- [[orcfxapi/c-api/C_RecordExternalFunctionError.md|C_RecordExternalFunctionError]] — Record error in ext fn
- [[orcfxapi/c-api/C_RegisterExternalFunctionResult.md|C_RegisterExternalFunctionResult]] — Register ext fn result
- [[orcfxapi/c-api/C_RegisterLicenceNotFoundHandler.md|C_RegisterLicenceNotFoundHandler]] — Register licence handler
- [[orcfxapi/c-api/C_SetCorrectExternalFileReferencesHandler.md|C_SetCorrectExternalFileReferencesHandler]] — Set file ref handler

#### Progress & Batch (3)
- [[orcfxapi/c-api/C_SetProgressHandler.md|C_SetProgressHandler]] — Set progress callback
- [[orcfxapi/c-api/C_ProcessBatchScript.md|C_ProcessBatchScript]] — Execute batch script

#### Wizards & Helpers (14)
- [[orcfxapi/c-api/C_InvokeWizard.md|C_InvokeWizard]] — Invoke line type wizard
- [[orcfxapi/c-api/C_InvokeLineSetupWizard.md|C_InvokeLineSetupWizard]] — Invoke line setup wizard
- [[orcfxapi/c-api/C_ModifyModel.md|C_ModifyModel]] — Apply model modifications
- [[orcfxapi/c-api/C_MoveObjects.md|C_MoveObjects]] — Move selected objects
- [[orcfxapi/c-api/C_CreatePanelMesh.md|C_CreatePanelMesh]] — Create panel mesh (deprecated)
- [[orcfxapi/c-api/C_CreatePanelMesh2.md|C_CreatePanelMesh2]] — Create panel mesh
- [[orcfxapi/c-api/C_DestroyPanelMesh.md|C_DestroyPanelMesh]] — Destroy panel mesh
- [[orcfxapi/c-api/C_SavePanelMesh.md|C_SavePanelMesh]] — Save panel mesh
- [[orcfxapi/c-api/C_CopyBuffer.md|C_CopyBuffer]] — Copy memory buffer
- [[orcfxapi/c-api/C_FreeBuffer.md|C_FreeBuffer]] — Free memory buffer
- [[orcfxapi/c-api/C_SetCallerLong.md|C_SetCallerLong]] — Store caller-specified value
- [[orcfxapi/c-api/C_SetModelThreadCount.md|C_SetModelThreadCount]] — Set thread count

#### Other Utilities (12)
- [[orcfxapi/c-api/C_GetDLLVersion.md|C_GetDLLVersion]] — Get DLL version
- [[orcfxapi/c-api/C_GetFileCreatorVersion.md|C_GetFileCreatorVersion]] — Get file version
- [[orcfxapi/c-api/C_GetBinaryFileType.md|C_GetBinaryFileType]] — Get binary file type
- [[orcfxapi/c-api/C_GetCompoundProperties.md|C_GetCompoundProperties]] — Get compound properties
- [[orcfxapi/c-api/C_GetModelHandle.md|C_GetModelHandle]] — Get model handle
- [[orcfxapi/c-api/C_GetObjectType.md|C_GetObjectType]] — Get object type
- [[orcfxapi/c-api/C_GetObjectTypeName.md|C_GetObjectTypeName]] — Get object type name
- [[orcfxapi/c-api/C_GetNumOfSamples.md|C_GetNumOfSamples]] — Get sample count
- [[orcfxapi/c-api/C_GetNumOfWarnings.md|C_GetNumOfWarnings]] — Get warning count
- [[orcfxapi/c-api/C_GetWarningText.md|C_GetWarningText]] — Get warning text
- [[orcfxapi/c-api/C_GetRecommendedTimeSteps.md|C_GetRecommendedTimeSteps]] — Get recommended time steps
- [[orcfxapi/c-api/C_GetUnitsConversionFactor.md|C_GetUnitsConversionFactor]] — Get units conversion factor
- [[orcfxapi/c-api/C_GetNodeSeabedFrictionTargetPositions.md|C_GetNodeSeabedFrictionTargetPositions]] — Get seabed friction target positions
- [[orcfxapi/c-api/C_GetLineTypeHandles.md|C_GetLineTypeHandles]] — Get line type handles
- [[orcfxapi/c-api/C_GetNearestNodeArclength.md|C_GetNearestNodeArclength]] — Get nearest node arclength
- [[orcfxapi/c-api/C_GetNodeArclengths.md|C_GetNodeArclengths]] — Get node arclengths
- *... plus 50+ more Get* result/variable/state accessors (full listing in c-api/ directory)*

### Structs & Types

**99 structs, callbacks, and constants:**

#### Core Object Structs (10)
- [[orcfxapi/structs/TObjectExtra.md|TObjectExtra]] — Extra data specification for result queries (deprecated)
- [[orcfxapi/structs/TObjectExtra2.md|TObjectExtra2]] — Extra data specification v2
- [[orcfxapi/structs/TObjectInfo.md|TObjectInfo]] — Object information and properties
- [[orcfxapi/structs/TObjectName.md|TObjectName]] — Object name buffer
- [[orcfxapi/structs/TObjectTags.md|TObjectTags]] — Object tag key-value pairs
- [[orcfxapi/structs/TOrcFxAPIHandle.md|TOrcFxAPIHandle]] — Opaque API handle
- [[orcfxapi/structs/TNewModelParams.md|TNewModelParams]] — New model parameters
- [[orcfxapi/structs/TCreateModelParams.md|TCreateModelParams]] — Create model parameters
- [[orcfxapi/structs/TDLLVersion.md|TDLLVersion]] — DLL version information
- [[orcfxapi/structs/TVarInfo.md|TVarInfo]] — Variable information

#### Time & Results (14)
- [[orcfxapi/structs/TPeriod.md|TPeriod]] — Time period specification
- [[orcfxapi/structs/TArclengthRange.md|TArclengthRange]] — Arc length range specification
- [[orcfxapi/structs/TTimeHistorySpecification.md|TTimeHistorySpecification]] — Time history spec
- [[orcfxapi/structs/TTimeHistorySummarySpecification.md|TTimeHistorySummarySpecification]] — Summary spec
- [[orcfxapi/structs/TTimeSteps.md|TTimeSteps]] — Time step data
- [[orcfxapi/structs/TSimulationTimeStatus.md|TSimulationTimeStatus]] — Simulation time status
- [[orcfxapi/structs/TTimeSeriesStatistics.md|TTimeSeriesStatistics]] — Time series statistics
- [[orcfxapi/structs/TGraphCurve.md|TGraphCurve]] — Graph curve data
- [[orcfxapi/structs/TCurveName.md|TCurveName]] — Curve name
- [[orcfxapi/structs/TRangeGraphCurveNames.md|TRangeGraphCurveNames]] — Range graph curve names
- [[orcfxapi/structs/THistogramOutputPointDetails.md|THistogramOutputPointDetails]] — Histogram point details
- [[orcfxapi/structs/THistogramOutputPointDetails2.md|THistogramOutputPointDetails2]] — v2
- [[orcfxapi/structs/TCycleBin.md|TCycleBin]] — Cycle histogram bin
- [[orcfxapi/structs/TStatisticsQuery.md|TStatisticsQuery]] — Statistics query

#### Fatigue (9)
- [[orcfxapi/structs/TFatigueComponentOutputPointDetails.md|TFatigueComponentOutputPointDetails]] — Component details
- [[orcfxapi/structs/TFatigueDeterministicLoadCaseDamage.md|TFatigueDeterministicLoadCaseDamage]] — Deterministic damage
- [[orcfxapi/structs/TFatigueHomogeneousPipeOutputPointDetails.md|TFatigueHomogeneousPipeOutputPointDetails]] — Pipe details
- [[orcfxapi/structs/TFatigueHomogeneousPipeOutputPointDetails2.md|TFatigueHomogeneousPipeOutputPointDetails2]] — v2
- [[orcfxapi/structs/TFatigueMooringOutputPointDetails.md|TFatigueMooringOutputPointDetails]] — Mooring details
- [[orcfxapi/structs/TFatigueOverallDamage.md|TFatigueOverallDamage]] — Overall damage summary
- [[orcfxapi/structs/TFatigueShear7LoadCaseDamage.md|TFatigueShear7LoadCaseDamage]] — SHEAR7 damage
- [[orcfxapi/structs/TFatigueShear7OutputPointDetails.md|TFatigueShear7OutputPointDetails]] — SHEAR7 details
- [[orcfxapi/structs/TFatigueSpectralLoadCaseDamage.md|TFatigueSpectralLoadCaseDamage]] — Spectral damage

#### Frequency Domain (3)
- [[orcfxapi/structs/TFrequencyDomainProcessComponent.md|TFrequencyDomainProcessComponent]] — Process component
- [[orcfxapi/structs/TFrequencyDomainProcessComponent2.md|TFrequencyDomainProcessComponent2]] — v2
- [[orcfxapi/structs/TFrequencyDomainResults.md|TFrequencyDomainResults]] — FD results

#### Diffraction (3)
- [[orcfxapi/structs/TDiffractionBodyHydrostaticInfo.md|TDiffractionBodyHydrostaticInfo]] — Hydrostatic info
- [[orcfxapi/structs/TDiffractionPanelGeometry.md|TDiffractionPanelGeometry]] — Panel geometry
- [[orcfxapi/structs/TDiffractionWaveComponent.md|TDiffractionWaveComponent]] — Wave component

#### Wave, Wind & Environment (7)
- [[orcfxapi/structs/TWaveComponent.md|TWaveComponent]] — Wave component data
- [[orcfxapi/structs/TWaveComponent2.md|TWaveComponent2]] — Wave component v2
- [[orcfxapi/structs/TWindComponent.md|TWindComponent]] — Wind component data
- [[orcfxapi/structs/TWaveScatterBin.md|TWaveScatterBin]] — Wave scatter bin
- [[orcfxapi/structs/TWaveScatterAutomationSpecification.md|TWaveScatterAutomationSpecification]] — Automation spec
- [[orcfxapi/structs/TWamitGdfHeader.md|TWamitGdfHeader]] — WAMIT GDF header
- [[orcfxapi/structs/TPanel.md|TPanel]] — Panel mesh panel

#### Modal Analysis (4)
- [[orcfxapi/structs/TModalAnalysisSpecification.md|TModalAnalysisSpecification]] — Modal analysis spec
- [[orcfxapi/structs/TModeDetails.md|TModeDetails]] — Mode details
- [[orcfxapi/structs/TModeLoad.md|TModeLoad]] — Mode load data
- [[orcfxapi/structs/TModeLoadOutputPoint.md|TModeLoadOutputPoint]] — Load output point

#### Extreme Statistics (3)
- [[orcfxapi/structs/TExtremeStatisticsSpecification.md|TExtremeStatisticsSpecification]] — Specification
- [[orcfxapi/structs/TExtremeStatisticsOutput.md|TExtremeStatisticsOutput]] — Output results
- [[orcfxapi/structs/TExtremeStatisticsQuery.md|TExtremeStatisticsQuery]] — Query parameters

#### Parameters & Specifications (12)
- [[orcfxapi/structs/TRunSimulationParameters.md|TRunSimulationParameters]] — Run simulation options
- [[orcfxapi/structs/TSolveEquationParameters.md|TSolveEquationParameters]] — Equation solver options
- [[orcfxapi/structs/TPanelPressureParameters.md|TPanelPressureParameters]] — Panel pressure options
- [[orcfxapi/structs/TPanelMeshImportOptions.md|TPanelMeshImportOptions]] — Panel mesh import options
- [[orcfxapi/structs/TViewParameters.md|TViewParameters]] — 3D view parameters
- [[orcfxapi/structs/TAirGapReportParameters.md|TAirGapReportParameters]] — Air gap report options
- [[orcfxapi/structs/TLineClashingReportParameters.md|TLineClashingReportParameters]] — Clashing report options
- [[orcfxapi/structs/TAVIFileParameters.md|TAVIFileParameters]] — AVI file options
- [[orcfxapi/structs/TShear7MdsFileParameters.md|TShear7MdsFileParameters]] — SHEAR7 MDS options
- [[orcfxapi/structs/TVIVAModesFilesParameters.md|TVIVAModesFilesParameters]] — VIVA modes options
- [[orcfxapi/structs/TUseCalculatedPositionsForStaticsParameters.md|TUseCalculatedPositionsForStaticsParameters]] — Pos params
- [[orcfxapi/structs/TScalarStructValue.md|TScalarStructValue]] — Scalar value with data type

#### Instantaneous Calculation (7)
- [[orcfxapi/structs/TBuoyInstantaneousCalculationData.md|TBuoyInstantaneousCalculationData]] — 3D buoy data
- [[orcfxapi/structs/TConstraintInstantaneousCalculationData.md|TConstraintInstantaneousCalculationData]] — Constraint data
- [[orcfxapi/structs/TNodeInstantaneousCalculationData.md|TNodeInstantaneousCalculationData]] — Node data
- [[orcfxapi/structs/TTurbineInstantaneousCalculationData.md|TTurbineInstantaneousCalculationData]] — Turbine data
- [[orcfxapi/structs/TVesselInstantaneousCalculationData.md|TVesselInstantaneousCalculationData]] — Vessel data
- [[orcfxapi/structs/TWingInstantaneousCalculationData.md|TWingInstantaneousCalculationData]] — Wing data
- [[orcfxapi/structs/TExternallyCalculatedImposedMotionStructValue.md|TExternallyCalculatedImposedMotionStructValue]] — Ext imposed motion

#### External Functions (3)
- [[orcfxapi/structs/TExtFnInfo.md|TExtFnInfo]] — External function info
- [[orcfxapi/structs/TExtFnResultInfo.md|TExtFnResultInfo]] — External function result info
- [[orcfxapi/structs/TNodePreBendGeometry.md|TNodePreBendGeometry]] — Node pre-bend geometry

#### Move Objects (2)
- [[orcfxapi/structs/TMoveObjectPoint.md|TMoveObjectPoint]] — Move object point spec
- [[orcfxapi/structs/TMoveObjectSpecification.md|TMoveObjectSpecification]] — Move object spec

#### Other Structs (10)
- [[orcfxapi/structs/TComplex.md|TComplex]] — Complex number
- [[orcfxapi/structs/TCompoundProperties.md|TCompoundProperties]] — Compound properties
- [[orcfxapi/structs/TInterval.md|TInterval]] — Interval [min, max]
- [[orcfxapi/structs/TMemBuffer.md|TMemBuffer]] — Memory buffer
- [[orcfxapi/structs/TBitmapCanvasSaveFormat.md|TBitmapCanvasSaveFormat]] — Bitmap save format
- [[orcfxapi/structs/TVector,TMatrix.md|TVector/TMatrix]] — Vector and matrix wrapper
- [[orcfxapi/structs/TLineClashingReportParameters.md|TLineClashingReportParameters]] — Clashing report

#### Callback Types (10)
- [[orcfxapi/structs/ProgressHandlerProc.md|ProgressHandlerProc]] — Generic progress callback
- [[orcfxapi/structs/StaticsProgressHandlerProc.md|StaticsProgressHandlerProc]] — Statics progress callback
- [[orcfxapi/structs/DynamicsProgressHandlerProc.md|DynamicsProgressHandlerProc]] — Dynamics progress callback
- [[orcfxapi/structs/BatchScriptProgressHandlerProc.md|BatchScriptProgressHandlerProc]] — Batch script callback
- [[orcfxapi/structs/EnumerateObjectsProc.md|EnumerateObjectsProc]] — Enumerate objects callback
- [[orcfxapi/structs/EnumerateVarsProc.md|EnumerateVarsProc]] — Enumerate vars callback
- [[orcfxapi/structs/CorrectExternalFileReferencesProc.md|CorrectExternalFileReferencesProc]] — File ref correction callback
- [[orcfxapi/structs/LicenceNotFoundHandlerProc.md|LicenceNotFoundHandlerProc]] — Licence error callback
- [[orcfxapi/structs/SolveEquationCalcYProc.md|SolveEquationCalcYProc]] — Equation calc callback
- [[orcfxapi/structs/StringProgressHandlerProc.md|StringProgressHandlerProc]] — String progress callback

#### Constants (6)
- [[orcfxapi/structs/OrcinaDefaultReal.md|OrcinaDefaultReal]] — Default real sentinel
- [[orcfxapi/structs/OrcinaDefaultWord.md|OrcinaDefaultWord]] — Default word sentinel
- [[orcfxapi/structs/OrcinaDittoReal.md|OrcinaDittoReal]] — Ditto real sentinel
- [[orcfxapi/structs/OrcinaInfinity.md|OrcinaInfinity]] — Infinity sentinel
- [[orcfxapi/structs/OrcinaNullReal.md|OrcinaNullReal]] — Null real sentinel
- [[orcfxapi/structs/OrcinaUndefinedReal.md|OrcinaUndefinedReal]] — Undefined real sentinel

### Python Interface
- [[orcfxapi/source-summaries/Pythoninterface,Introduction.md|Python interface: Introduction]] — Why Python, how the interface wraps the C API, quick example
- [[orcfxapi/source-summaries/Pythoninterface,Installation.md|Python interface: Installation]] — Installing Python, NumPy, OrcFxAPI module; embedded vs non-embedded Python; virtual environments; troubleshooting
- [[orcfxapi/source-summaries/Pythoninterface,Creatingobjects.md|Python interface: Creating objects]] — Creating/accessing model objects, built-in objects, CreateObject
- [[orcfxapi/source-summaries/Pythoninterface,Objectdata.md|Python interface: Object data]] — Attribute-style data access, indexed data, boolean, wave trains, vessel types, wizards, polar coords, colour, fatigue data
- [[orcfxapi/source-summaries/Pythoninterface,Results.md|Python interface: Results]] — Time history extraction, range graphs, specifying periods and object extras
- [[orcfxapi/source-summaries/Pythoninterface,Runningmodels.md|Python interface: Running models]] — Opening files, running simulations, statics, saving, batch scripts, progress handlers

- [[orcfxapi/python/Model.md|Model]] — Model construction, data loading/saving, simulation execution, progress handlers, object management, view rendering, frequency domain methods
- [[orcfxapi/python/OrcFxAPImodule.md|OrcFxAPI module]] — Module-level functions: vectors, version/location, special values, panel mesh I/O, mooring stiffness, extreme statistics helpers, licence handling
- [[orcfxapi/python/OrcaFlexObject.md|OrcaFlexObject]] — Base object class: data access, group structure, result extraction (time histories, summaries, frequency domain, statistics), reporting
- [[orcfxapi/python/OrcaFlexLineObject.md|OrcaFlexLineObject]] — Line subclass: range graphs, arc length queries, pre-bend geometry, SHEAR7/VIVA export, line clashing reports
- [[orcfxapi/python/OrcaFlexVesselObject.md|OrcaFlexVesselObject]] — Vessel subclass: air gap, panel pressure at air gap points
- [[orcfxapi/python/ObjectExtra.md|ObjectExtra]] — ObjectExtra helpers for all object types: 18 attributes including bending, torsion, drag, stress
- [[orcfxapi/python/Period.md|Period]] — Period specification for time history result extraction
- [[orcfxapi/python/ArclengthRange.md|ArclengthRange]] — Arc length range specification for range graph results
- [[orcfxapi/python/ViewParameters.md|ViewParameters]] — Parameters for 3D view rendering: camera, drawing options, highlighting
- [[orcfxapi/python/ViewFilter.md|ViewFilter]] — View filter to control which model components are drawn in 3D view
- [[orcfxapi/python/MoveObjectPoint.md|MoveObjectPoint]] — Specifies which point of which object to move in the move objects wizard
- [[orcfxapi/python/MoveObjectSpecification.md|MoveObjectSpecification]] — Specifies how points should be moved (5 helper functions for different movement types)
- [[orcfxapi/python/SolveEquationParameters.md|SolveEquationParameters]] — Optional parameters to control numerical solver behaviour
- [[orcfxapi/python/PanelPressureParameters.md|PanelPressureParameters]] — Which water pressure components to include in panel pressure calculation
- [[orcfxapi/python/AVIFile.md|AVIFile]] — Video file creation: AddFrame, Close, context manager (OpenAVIFile)
- [[orcfxapi/python/BitmapCanvas.md|BitmapCanvas]] — Multi-snapshot bitmap canvas: Draw, Save/SaveMem, Close, context managers
- [[orcfxapi/python/Modes.md|Modes]] — Modal analysis: mode periods, shapes, loads; ModalAnalysisSpecification
- [[orcfxapi/python/WaveScatter.md|WaveScatter]] — Wave scatter analysis: scatter tables, automation files, fatigue analysis files
- [[orcfxapi/python/OrcaFlex6DBuoyObject.md|OrcaFlex6DBuoyObject]] — 6D buoy Python class
- [[orcfxapi/python/OrcaFlexTurbineObject.md|OrcaFlexTurbineObject]] — Turbine Python class
- [[orcfxapi/python/OrcaFlexWizardObject.md|OrcaFlexWizardObject]] — Wizard Python class
- [[orcfxapi/python/FatigueAnalysis.md|FatigueAnalysis]] — Fatigue analysis helper
- [[orcfxapi/python/ExtremeStatistics.md|ExtremeStatistics]] — Extreme statistics helper
- [[orcfxapi/python/ExtremeStatisticsOutput.md|ExtremeStatisticsOutput]] — Extreme statistics output
- [[orcfxapi/python/ExtremeStatisticsQuery.md|ExtremeStatisticsQuery]] — Extreme statistics query
- [[orcfxapi/python/ExtremeStatisticsSpecification.md|ExtremeStatisticsSpecification]] — Extreme statistics spec
- [[orcfxapi/python/LinkedStatistics.md|LinkedStatistics]] — Linked statistics helper
- [[orcfxapi/python/CollatedResults.md|CollatedResults]] — Collated results helper
- [[orcfxapi/python/WaveComponent.md|WaveComponent]] — Wave component helper
- [[orcfxapi/python/WindComponent.md|WindComponent]] — Wind component helper
- [[orcfxapi/python/FrequencyDomainProcessComponent.md|FrequencyDomainProcessComponent]] — Freq domain process
- [[orcfxapi/python/Diffraction.md|Diffraction]] — Diffraction analysis helper
- [[orcfxapi/python/DiffractionWaveComponent.md|DiffractionWaveComponent]] — Diffraction wave component

### MATLAB Interface

- [[orcfxapi/matlab/ofx.md|ofx]] — Static utility class: general functions, constants
- [[orcfxapi/matlab/ofxModel.md|ofxModel]] — OrcaFlex model interface
- [[orcfxapi/matlab/ofxObject.md|ofxObject]] — Base object class
- [[orcfxapi/matlab/ofxLineObject.md|ofxLineObject]] — Line object with SHEAR7/VIVA support
- [[orcfxapi/matlab/ofxVesselObject.md|ofxVesselObject]] — Vessel object with panel pressure
- [[orcfxapi/matlab/ofx6DBuoyObject.md|ofx6DBuoyObject]] — 6D buoy object
- [[orcfxapi/matlab/ofxTurbineObject.md|ofxTurbineObject]] — Turbine object
- [[orcfxapi/matlab/ofxDiffraction.md|ofxDiffraction]] — OrcaWave diffraction analysis
- [[orcfxapi/matlab/ofxFatigueAnalysis.md|ofxFatigueAnalysis]] — Fatigue analysis
- [[orcfxapi/matlab/ofxModes.md|ofxModes]] — Modal analysis
- [[orcfxapi/matlab/ofxWaveScatter.md|ofxWaveScatter]] — Wave scatter analysis
- [[orcfxapi/matlab/ofxExtremeStatistics.md|ofxExtremeStatistics]] — Extreme statistics
- [[orcfxapi/matlab/ofxLinkedStatistics.md|ofxLinkedStatistics]] — Linked statistics
- [[orcfxapi/matlab/ofxBitmapCanvas.md|ofxBitmapCanvas]] — Bitmap canvas
- [[orcfxapi/matlab/ofxViewFilter.md|ofxViewFilter]] — View filter
- [[orcfxapi/matlab/ofxWizardObject.md|ofxWizardObject]] — Wizard object access

### Source Summaries

#### General & Getting Started
- [[orcfxapi/source-summaries/Introduction.md|Introduction]] — What OrcFxAPI is, DLL requirements, recommended language interfaces
- [[orcfxapi/source-summaries/Overview.md|Overview]] — Object-oriented model, API workflow (CreateModel → LoadSimulation → EnumerateObjects → GetTimeHistory → DestroyModel)
- [[orcfxapi/source-summaries/Orcina.md|Orcina]] — Company profile and contact information for Orcina Ltd.
- [[orcfxapi/source-summaries/Typicaluse.md|Typical use]] — Typical API usage patterns and code examples

#### Linking to OrcFxAPI
- [[orcfxapi/source-summaries/Python.md|Python]] — Python wrapper around the OrcFxAPI DLL
- [[orcfxapi/source-summaries/MATLAB.md|MATLAB]] — MATLAB wrapper around the OrcFxAPI DLL
- [[orcfxapi/source-summaries/C++.md|C++]] — C++ linking: header file, load-time/run-time linking, DLL location, dependencies, experimental OO wrapper
- [[orcfxapi/source-summaries/Delphi.md|Delphi]] — Delphi linking: import unit, load-time/run-time linking
- [[orcfxapi/source-summaries/DotNet.md|.net]] — Experimental .NET/C# P/Invoke interface

#### API Concepts
- [[orcfxapi/source-summaries/Errorhandling.md|Error handling]] — Error handling conventions in the API
- [[orcfxapi/source-summaries/Multithreading.md|Multithreading]] — Thread safety and multithreading considerations
- [[orcfxapi/source-summaries/Unicode.md|Unicode]] — Unicode text support

#### Model Building
- [[orcfxapi/source-summaries/Modelbuilding,Introduction.md|Model building: Introduction]] — Introduction to building models via the API
- [[orcfxapi/source-summaries/Modelbuilding,Creatingobjects.md|Model building: Creating objects]] — Creating objects in a model
- [[orcfxapi/source-summaries/Modelbuilding,Settingthedata.md|Model building: Setting the data]] — Setting data on model objects
- [[orcfxapi/source-summaries/Modelbuilding,Morecomplexdata.md|Model building: More complex data]] — Handling complex data types
- [[orcfxapi/source-summaries/Modelbuilding,Anexample.md|Model building: An example]] — Worked example of model building

#### Python Interface
- [[orcfxapi/source-summaries/Pythoninterface,Introduction.md|Python interface: Introduction]] — Why Python, how the interface wraps the C API, quick example
- [[orcfxapi/source-summaries/Pythoninterface,Installation.md|Python interface: Installation]] — Installing Python/NumPy/OrcFxAPI; embedded vs non-embedded; virtual environments; troubleshooting
- [[orcfxapi/source-summaries/Pythoninterface,Creatingobjects.md|Python interface: Creating objects]] — Creating/accessing model objects, built-in objects, CreateObject
- [[orcfxapi/source-summaries/Pythoninterface,Objectdata.md|Python interface: Object data]] — Attribute-style data access, indexed data, boolean, wave trains, vessel types, wizards, fatigue data
- [[orcfxapi/source-summaries/Pythoninterface,Results.md|Python interface: Results]] — Time history extraction, range graphs, Period and ObjectExtra parameters
- [[orcfxapi/source-summaries/Pythoninterface,Runningmodels.md|Python interface: Running models]] — Opening files, RunSimulation, CalculateStatics, batch scripts, progress handlers

#### External Functions
- [[orcfxapi/source-summaries/Externalfunctions.md|External functions]] — External function system overview
- [[orcfxapi/source-summaries/Externallycalculatedaxialstiffness.md|Ext. calculated axial stiffness]] — External function-defined axial stiffness
- [[orcfxapi/source-summaries/Externallycalculatedbendstiffness.md|Ext. calculated bend stiffness]] — External function-defined bend stiffness
- [[orcfxapi/source-summaries/Externallycalculatedtorsionalstiffness.md|Ext. calculated torsional stiffness]] — External function-defined torsional stiffness

#### Python External Functions (16)
- [[orcfxapi/source-summaries/Pythonexternalfunctions.md|Python external functions]] — System overview
- [[orcfxapi/source-summaries/Pythonexternalfunctions,ExternalFunctionInfo.md|ExternalFunctionInfo]] — Function metadata
- [[orcfxapi/source-summaries/Pythonexternalfunctions,ExternallyCalculatedImposedMotion.md|Externally Calculated Imposed Motion]] — ECM interface
- [[orcfxapi/source-summaries/Pythonexternalfunctions,ExternallyCalculatedScalarImposedMotion.md|Scalar ECM]] — Scalar variant
- [[orcfxapi/source-summaries/Pythonexternalfunctions,InstantaneousCalculationData.md|Instantaneous Calculation Data]] — Data struct reference
- [[orcfxapi/source-summaries/Pythonexternalfunctionexamples,Introduction.md|Examples: Introduction]] — 11 worked examples overview
- [[orcfxapi/source-summaries/Pythonexternalfunctionexamples,Currentfunctions.md|Example: Current functions]] — Custom current profiles
- [[orcfxapi/source-summaries/Pythonexternalfunctionexamples,Currentfunctionsusedelsewhere.md|Example: Current functions elsewhere]] — Shared current functions
- [[orcfxapi/source-summaries/Pythonexternalfunctionexamples,Dynamicpositioningsystem.md|Example: DP system]] — Dynamic positioning controller
- [[orcfxapi/source-summaries/Pythonexternalfunctionexamples,Externallycalculatedvesselmotion.md|Example: Vessel motion]] — External vessel motion
- [[orcfxapi/source-summaries/Pythonexternalfunctionexamples,Linestressexternalresult.md|Example: Line stress result]] — Custom stress result
- [[orcfxapi/source-summaries/Pythonexternalfunctionexamples,Linetypeaxialstiffness.md|Example: Axial stiffness]] — Custom axial stiffness
- [[orcfxapi/source-summaries/Pythonexternalfunctionexamples,Linetypebendstiffness.md|Example: Bend stiffness]] — Custom bend stiffness
- [[orcfxapi/source-summaries/Pythonexternalfunctionexamples,PIDcontroller.md|Example: PID controller]] — PID controller implementation
- [[orcfxapi/source-summaries/Pythonexternalfunctionexamples,Vesselclearanceexternalresult.md|Example: Clearance result]] — Custom vessel clearance
- [[orcfxapi/source-summaries/Pythonexternalfunctionexamples,Wingangledepthcontrol.md|Example: Wing depth]] — Wing angle depth control

#### Native External Functions (12)
- [[orcfxapi/source-summaries/Nativeexternalfunctions.md|Native external functions]] — C/C++ external function system
- [[orcfxapi/source-summaries/Nativeexternalfunctions,Capabilities.md|Capabilities]] — What native functions can do
- [[orcfxapi/source-summaries/Nativeexternalfunctions,Instantaneouscalculationdata.md|Instantaneous calculation data]] — Data at calculation instants
- [[orcfxapi/source-summaries/Nativeexternalfunctions,Results.md|Results]] — Result reporting
- [[orcfxapi/source-summaries/Nativeexternalfunctions,Statestorage.md|State storage]] — State management
- [[orcfxapi/source-summaries/Nativeexternalfunctions,Threadsafety.md|Thread safety]] — Threading considerations
- [[orcfxapi/source-summaries/Nativeexternalfunctionexamples,Introduction.md|Examples: Introduction]] — 6 worked examples
- [[orcfxapi/source-summaries/Nativeexternalfunctionexamples,Dynamicpositioningsystem.md|Example: DP system]] — DP controller
- [[orcfxapi/source-summaries/Nativeexternalfunctionexamples,Linestressexternalresult.md|Example: Line stress]] — Custom stress
- [[orcfxapi/source-summaries/Nativeexternalfunctionexamples,Linetypebendstiffness.md|Example: Bend stiffness]] — Custom stiffness
- [[orcfxapi/source-summaries/Nativeexternalfunctionexamples,PIDcontroller.md|Example: PID]] — PID controller
- [[orcfxapi/source-summaries/Nativeexternalfunctionexamples,Winganglefunctions.md|Example: Wing functions]] — Wing angle control

#### MATLAB Interface Source Pages (7)
- [[orcfxapi/source-summaries/MATLABinterface,Introduction.md|MATLAB: Introduction]] — MATLAB wrapper overview
- [[orcfxapi/source-summaries/MATLABinterface,Installation.md|MATLAB: Installation]] — Installation guide
- [[orcfxapi/source-summaries/MATLABinterface,Creatingobjects.md|MATLAB: Creating objects]] — Object creation
- [[orcfxapi/source-summaries/MATLABinterface,Objectdata.md|MATLAB: Object data]] — Data access
- [[orcfxapi/source-summaries/MATLABinterface,Runningmodels.md|MATLAB: Running models]] — Simulation execution
- [[orcfxapi/source-summaries/MATLABinterface,Results.md|MATLAB: Results]] — Result extraction
- [[orcfxapi/source-summaries/MATLABinterface,Anexample.md|MATLAB: An example]] — Worked example

## Synthesis — Cross-Product Knowledge
- [[synthesis/index.md|Engineering Toolchain Index]] — Hub page for the in-house toolchain built on top of OrcaFlex
- [[synthesis/orcaflex-vs-api.md|OrcaFlex vs OrcFxAPI]] — When to use GUI vs API, capability comparison, workflow guidance
- [[synthesis/data-model-mapping.md|Data Model Mapping]] — How API objects and data items map to OrcaFlex GUI model

### Pipeline & Workflow
- [[synthesis/workflow-overview.md|Workflow Overview]] — 3-stage simulation pipeline: batch creation -> contour postprocessing -> IC analysis
- [[synthesis/logging-architecture.md|Logging Architecture]] — Three-tier logging: batch audit log, SQLite ledger, runtime Python logging

### Core Tools
- [[synthesis/ooe-package.md|ooe Package]] — Python package architecture, subpackages, key functions, end-to-end recipes
- [[synthesis/batch-scheduler.md|Batch Scheduler]] — `run_orcaflex_parallel.py`: priority-aware, dynamically scalable batch execution
- [[synthesis/batch-gui.md|Batch GUI (Tunaflex)]] — PySide6 GUI for batch simulation management with Amber Fluent theme

### Physics & Computation
- [[synthesis/constraint-systems.md|Constraint Systems]] — Constraint model taxonomy: Basic -> Mode 9 -> 9B -> Model E full 6-DOF
- [[synthesis/udr-system.md|UDR System]] — 30 User Defined Results: calculation patterns, embedding workflow, unit codes
