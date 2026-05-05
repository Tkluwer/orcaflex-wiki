---
title: "Lines: Analytic catenary compatibility"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Lines,Analyticcatenarycompatibility.htm"
toc_path: "Modelling, data and results|Lines"
source_hash: "c6a055680c0042935895b77ce5d455cd16203efe.html"
topics: ["line", "analytic catenary", "compatibility", "blocked features", "ignored features"]
entities_referenced: ["Line"]
concepts_referenced: ["analytic catenary", "compatibility", "blocked features", "ignored line type features", "ignored line features"]
related_pages: ["Lines,Analyticcatenary.md", "Linedata,Analyticcatenary.md", "Linedata,Structure.md", "Linedata,Contents.md", "Linedata,Attachments.md", "Linedata,Mid-lineconnections.md", "Linedata,Endconnections.md", "Linedata,Pre-bend.md", "Linedata,Feeding.md", "Linedata,Statics.md", "Linedata,Staticsconvergence.md", "Linedata,Fluidloads.md", "Linedata,Appliedloads.md", "Linedata,Seabed.md", "Linetypes,Structuredata.md", "Modalanalysis,Dataandresults.md", "Fatigueanalysis,Data.md", "VIVanalysis.md", "Supports,Data.md", "Linecontact,Data.md", "Linetypes,Geometry,massexpansiondata.md", "Linetypes,Dragliftdata.md", "Linetypes,Stressdata.md", "Linetypes,Frictiondata.md", "Linetypes,Addedmass,inertia,slamdata.md", "Linetypes,Coatingsliningsdata.md", "Linetypes,Limitsdata.md"]
last_ingested: "2026-05-05"
---
# Lines: Analytic catenary compatibility

## Summary
This page provides the definitive list of which line model features are compatible with the analytic catenary representation. Features are categorised into three groups: Compatible features (8 items including weight, buoyancy, multiple sections, contents, axial stiffness, flat seabed contact, axial friction, and clump attachments), Blocked features (13 items that will trigger an error message, including profiled diameter, statics VIV, supported lines, inactive parts, free/released ends, bottom end connected to another object, top end below seabed, non-clump attachments, mid-line connections, modal analysis, fatigue analysis, and axial static-dynamic stiffness), Ignored line type features (18 items silently ignored), and Ignored line features (19 items silently ignored, including torsion, P-y model, wave calculation method, end orientations, statics data, pre-bend, slug flow, applied loads, and line contact).

## Key Content

We here provide a definitive list of features of the line model which are compatible with the analytic catenary representation. Of the features that are not compatible, some are completely blocked -- OrcaFlex will display an error message -- and some are just ignored by the analytic catenary calculation.

### Compatible features

1. Weight
2. Buoyancy
3. Multiple line sections
4. Contents
5. Axial stiffness
6. Contact with a flat seabed
7. Axial seabed friction
8. Clump attachments

### Blocked features

1. Profiled line type outer diameter
2. Statics VIV
3. Supported lines
4. Inactive parts
5. Free ends or ends that get released during the simulation
6. Bottom end connected to another object
7. Top end below the seabed
8. Attachments other than clumps
9. Other objects connected to the line
10. Mid-line connections
11. Single line modal analysis
12. Fatigue analysis
13. Axial static-dynamic stiffness

### Ignored line type features

1. Inner diameter/bore
2. Centre of mass
3. Bulk modulus
4. Inertia
5. Coatings and linings
6. Limits
7. Bend stiffness
8. Poisson ratio
9. Torsional stiffness
10. Tension/torque coupling
11. Additional bending stiffness
12. Contact diameter and stiffness
13. Solid contact
14. Added mass, inertia and slam data
15. Drag and lift
16. Stress diameters, allowable stress, stress loading factors
17. Normal seabed friction
18. Structural damping

### Ignored line features

1. Torsion
2. P-y model
3. Wave calculation method
4. End orientations
5. End connection stiffnesses
6. Statics data: included in statics, step 1 statics method, step 2 statics method, include seabed friction, lay azimuth, as laid tension
7. As laid tension
8. Line structure: expansion factor, target segment length, number of segments, clash check
9. Line feeding
10. Pre-bend
11. Slug flow
12. Applied loads
13. Static convergence parameters
14. Fluid loads: drag formulation, disturbance vessel, wake
15. Dynamics VIV
16. Line contact
17. Line clearance results
18. Line seabed sections
19. Line covered sections

## Cross-References
- [[Lines,Analyticcatenary.md|Lines: Analytic catenary]] -- overview of the analytic catenary representation
- [[Linedata,Analyticcatenary.md|Line data: Analytic catenary]] -- solution grid data
- [[Linedata,Structure.md|Line data: Structure]] -- line sections and clash check
- [[Linedata,Contents.md|Line data: Contents]] -- slug flow
- [[Linedata,Attachments.md|Line data: Attachments]] -- non-clump attachments
- [[Linedata,Mid-lineconnections.md|Line data: Mid-line connections]] -- blocked for analytic catenary
- [[Linedata,Endconnections.md|Line data: End connections]] -- end orientations and stiffnesses
- [[Linedata,Pre-bend.md|Line data: Pre-bend]] -- ignored for analytic catenary
- [[Linedata,Feeding.md|Line data: Feeding]] -- ignored for analytic catenary
- [[Linedata,Statics.md|Line data: Statics]] -- statics data ignored
- [[Linedata,Staticsconvergence.md|Line data: Statics convergence]] -- ignored
- [[Linedata,Fluidloads.md|Line data: Fluid loads]] -- drag formulation, wake ignored
- [[Linedata,Appliedloads.md|Line data: Applied loads]] -- ignored
- [[Linedata,Seabed.md|Line data: Seabed]] -- seabed and covered sections ignored
- [[Linetypes,Structuredata.md|Line types: Structure data]] -- bend stiffness, torsional stiffness, etc. ignored
- [[Modalanalysis,Dataandresults.md|Modal analysis: Data and results]] -- blocked
- [[Fatigueanalysis,Data.md|Fatigue analysis: Data]] -- blocked
- [[VIVanalysis.md|VIV analysis]] -- statics VIV blocked, dynamics VIV ignored
- [[Supports,Data.md|Supports: Data]] -- blocked
- [[Linecontact,Data.md|Line contact: Data]] -- ignored
- [[Linetypes,Geometry,massexpansiondata.md|Line types: Geometry, mass expansion data]] -- various ignored features
- [[Linetypes,Dragliftdata.md|Line types: Drag/lift data]] -- ignored
- [[Linetypes,Stressdata.md|Line types: Stress data]] -- ignored
- [[Linetypes,Frictiondata.md|Line types: Friction data]] -- normal friction ignored
- [[Linetypes,Addedmass,inertia,slamdata.md|Line types: Added mass, inertia, slam data]] -- ignored
- [[Linetypes,Coatingsliningsdata.md|Line types: Coatings/linings data]] -- ignored
- [[Linetypes,Limitsdata.md|Line types: Limits data]] -- ignored
