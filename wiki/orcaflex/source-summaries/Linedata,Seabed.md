---
title: "Line data: Seabed"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linedata,Seabed.htm"
toc_path: "Modelling, data and results|Lines|Line data"
source_hash: "3ae0e93ad9943fdb4725c77730a83f4ef7f85a56.html"
topics: ["line", "seabed", "friction", "soil-resistance", "buried-lines", "cover", "upheaval-buckling", "linedata"]
entities_referenced: ["Line", "LineType", "CoverType"]
concepts_referenced: ["seabed-interaction", "normal-resistance", "tangential-resistance", "decoupled-friction", "coupled-friction", "contact-forces-at-centreline", "seabed-sections", "normal-stiffness", "lateral-stiffness", "axial-stiffness", "damping", "friction-coefficient", "resistance-profiles", "normalised-resistance", "unloading-stiffness", "covered-sections", "as-buried-seabed-penetration", "cover-height", "cover-height-model", "cover-type", "upheaval-buckling", "restart-analysis", "nonlinear-soil-model", "Coulomb-friction"]
related_pages: ["Linedata.md", "Linedata,Statics.md", "Frictiontheory.md", "Environment,Seabeddata.md", "Variabledata.md", "Linetypes,Frictiondata.md", "Linetypes,Contactdata.md", "Linetheory,Seabedtangentialresistance.md", "Linetheory,Buriedlines.md", "Linetheory,Buriedlineexamples.md", "Covertypes.md", "Lines,Analyticcatenary.md", "Restartanalyses.md", "Pythonvariabledata.md", "Generaldata,Dynamics.md"]
last_ingested: "2026-05-05"
---
# Line data: Seabed

## Summary
This page documents the seabed interaction data for OrcaFlex lines. It covers control of normal and tangential resistance between the line and seabed, including the decouple lateral/axial friction option, contact force application at the centreline (relevant for torsion), per-arc-length seabed sections with customizable stiffness, damping, friction coefficients, and tangential resistance profiles, and the covered sections feature for modelling buried lines. Covered sections define as-buried seabed penetration, cover type, and cover height (which can be specified via cover height models using Python variable data), and provide the mechanism for modelling upheaval buckling resistance. A "warn if line leaves cover" option is also provided.

## Key Content

### Decouple Lateral and Axial Friction
When this option is selected, the [decoupled friction model](Frictiontheory.htm#DecoupledLateralAndAxialFriction) will be applied to this line whenever it makes contact with the seabed. If the option is not selected, then the [coupled friction model](Frictiontheory.htm#CoupledLateralAndAxialFriction) will be used.

### Apply Contact Forces at Centreline
Determines whether contact resistance forces (including [friction](Frictiontheory.htm) and general [tangential resistance profiles](#seabed-tangential-resistance-profiles)) [generate a moment](Frictiontheory.htm#MomentsInducedByFriction) about the line centreline. Applying the contact force at the contact point is appropriate in an idealised situation between two impenetrable solid surfaces. However, there may be other effects that are not being modelled, such as embedment of the line into soft soil, which make it more physically appropriate to ignore any twisting forces.

**Note:** This option is only available for lines that include [torsion](Linedata.htm#IncludeTorsion); if the line does not include torsion, then the friction force is always applied at the centreline.

## Seabed Sections
This table allows seabed contact properties to be controlled on a per arc length basis and permits general [tangential resistance profiles](Linetheory,Seabedtangentialresistance.htm) to be defined. Each row in the table specifies a particular arc length range within which to apply bespoke seabed contact behaviour.

### Arc Length From/To
Defines the arc length range, $[L_-, L_+)$, within which the bespoke contact data should be applied. Nodes of the line whose reference arc length, $L$, satisfies $L_- \leq L \lt L_+$, will be affected by the remaining data associated with this row. Setting $L_-$ (arc length from) equal to ~ means *beyond and including end A* of the line; setting $L_+$ (arc length to) equal to ~ means *up to and including end B* of the line.

**Warning:** It is inadvisable to choose $L_-$ or $L_+$ to lie exactly on a node. If this happens, numerical precision issues may make it hard to predict which side of the boundary the node in question will fall.

### Normal Stiffness
The seabed normal stiffness. Either a constant value or [variable data](Variabledata.htm), overriding the [seabed normal stiffness](Environment,Seabeddata.htm#SeabedStiffnessDamping) value of the environment. A value of N/A means that the environment value will continue to be used.

**Note:** The [nonlinear soil model](Environment,Seabeddata.htm#SeabedNonLinearModel) cannot be specified on a per arc length basis; only elastic stiffnesses are permitted. If an elastic stiffness has been defined in the seabed sections table, then the nonlinear soil model will not be used for the nodes within that seabed section and the elastic stiffness will be applied instead. Otherwise, the choice of whether to use the nonlinear soil model will be determined by the environment data.

### Lateral Stiffness
The seabed shear stiffness used to compute frictional forces in the lateral direction. A value of N/A means that the original [seabed shear stiffness](Environment,Seabeddata.htm#SeabedStiffnessDamping) determined by the environment data will be used; a value of ~ indicates that the normal stiffness value is to be used (in the case that the normal stiffness is nonlinear, then the value corresponding to zero penetration is used).

### Axial Stiffness
The seabed shear stiffness used to compute frictional forces in the axial direction. A value of N/A means that the original [seabed shear stiffness](Environment,Seabeddata.htm#SeabedStiffnessDamping) determined by the environment data will be used; a value of ~ means that the axial stiffness is the same as the lateral stiffness.

### Damping
The constant of proportionality of the damping force as a percentage of critical damping. A value of N/A means that the original [seabed damping](Environment,Seabeddata.htm#SeabedStiffnessDamping) determined by the environment data will be used. Seabed damping is always zero when using the [implicit integration scheme](Generaldata,Dynamics.htm#ImplicitIntegration).

### Lateral Friction Coefficient
The [friction coefficient](Frictiontheory.htm) for lateral motion of the line. A value of N/A means to use the [lateral friction coefficient](Linetypes,Frictiondata.htm) of the underlying line type.

### Axial Friction Coefficient
The friction coefficient for axial motion of the line. A value of N/A means to use the [axial friction coefficient](Linetypes,Frictiondata.htm) of the underlying line type; a value of ~ means that the axial friction coefficient is the same as the lateral friction coefficient.

**Warnings:**

| | |
|---|---|
| Each node of the line can be associated with at most one bespoke value (i.e. values that are not N/A) for each of the above properties (normal, lateral and axial stiffnesses; damping; lateral and axial friction coefficients). Multiple N/A values are permitted and will effectively be ignored. |
| Bespoke friction coefficients are not applied in [analytic catenary](Lines,Analyticcatenary.htm) calculations. For technical reasons, the friction coefficients of the underlying line type are always used by the analytic catenary model. |

### Lateral/Axial Resistance Profiles
The lateral and axial [resistance profiles](Linetheory,Seabedtangentialresistance.htm) that apply within the specified arc length range. These are specified by [variable data](Variabledata.htm) tables, with displacement as the independent value and *normalised resistance* as the dependent one. Normalised resistance is the ratio of the magnitude of the tangential resistance to the magnitude of the normal resistance. It is also known as *effective friction coefficient* because of the similarity with the standard definition of a friction coefficient, $\mu$.

For each profile table you must also define an [unloading stiffness](Linetheory,Seabedtangentialresistance.htm#UnloadingStiffness), $\lambda$. This can be set to ~, N/A, or any non-negative number. A value of ~ specifies that the initial slope of the profile, taken at zero displacement, will be used; a value of N/A specifies that the resistance unloads elastically upon reversal of motion (i.e. the resistance tracks back down the original profile whenever the displacement decreases).

The variable data table must define zero normalised resistance at zero displacement. This is to avoid a discontinuous force being applied following a change in the direction of motion. Failure to satisfy this condition will lead to an error message being displayed.

**Notes:**

| | |
|---|---|
| Resistance profiles are designed to be used in conjunction with Coulomb friction. Coulomb friction can be disabled, if desired, by simply setting the seabed friction coefficients to zero. |
| The [seabed friction policy](Linedata,Statics.htm#LineStaticsSeabedFrictionPolicy) also applies to lateral and axial seabed resistance profiles. |
| It is possible for a single node to have multiple resistance profiles associated with it. In this case, the resultant tangential resistance forces are summed. |
| In a [restart analysis](Restartanalyses.htm), the [internal history](Linetheory,Seabedtangentialresistance.htm) of the tangential resistance calculation will be persisted from the parent model, except in certain [circumstances](Linetheory,Seabedtangentialresistance.htm#Restarts). |

## Covered Sections
This feature can be used to model buried lines. Each row in the table specifies an interval of the line that has been buried. The material under which the line is buried is known as *cover*; it will tend to resist any upwards motion of the line, thereby protecting the line against upheaval buckling (UHB).

**Note:** The cover on top of a line is specified on a per arc length basis. This means that the cover above each line node moves with that node when it translates. The cover resistance always acts vertically and is a one dimensional function of the vertical separation between the line and the seabed. Motions of the node that are tangent to the seabed do not change the vertical separation and therefore do not change the value of the cover resistance.

### Arc Length From/To
Defines the arc length range, $[L_-, L_+)$, within which the nodes of the line are considered to be buried. Nodes of the line whose reference arc length, $L$, satisfies $L_- \leq L \lt L_+$, will be affected by the remaining data associated with this row. Setting $L_-$ (arc length from) equal to ~ means *beyond and including end A* of the line; setting $L_+$ (arc length to) equal to ~ means *up to and including end B* of the line.

**Warning:** It is inadvisable to choose $L_-$ or $L_+$ to lie exactly on a node. If this happens, numerical precision issues may make it hard to predict which side of the boundary the node in question will fall.

### As-Buried Seabed Penetration
The penetration into the seabed (of the nodes in the covered section) immediately after the line was buried. This specifies the vertical position of the underside of the line, relative to the seabed. The underside of the line is assumed to lie one outer contact radius (i.e. half the [outer contact diameter](Linetypes,Contactdata.htm#LineTypeOuterContactDiameter)) below each node.

The penetration can be either a constant value or a [variable data](Variabledata.htm) function of *covered arc length* (the arc length measured from the start of the covered section). It defines an origin for the cover resistance model that is analogous to the [as laid position](Linedata,Statics.htm#LineLayAzimuth) used to compute meaningful friction forces in statics.

Covered sections are primarily intended to be used in [restart analyses](Restartanalyses.htm). With this in mind, a special value of ~ indicates that the line is considered to have been buried in whatever position it was in at the start of the analysis. For a restart, this will be its position at the end of the parent analysis.

**Warning:** For a standard analysis, ~ should be used with care because the position at the start of the analysis will generally be its reset position. It is therefore advisable to set an actual value for the as-buried seabed penetration (i.e. not ~); or, even better, run a static analysis without cover first, then add the cover in a restart.

The seabed penetration can be positive or negative. Negative values mean that the underside of the line was above the seabed surface when it was buried. In this situation, the cover is considered to completely fill the gap between the line and the seabed. The associated [theory topic](Linetheory,Buriedlines.htm) explains this in more detail.

### Cover Type
The [cover type](Covertypes.htm) embodies the properties of the material under which this covered section is buried.

### Cover Height
The height of cover, measured from the uppermost point of the line's cross-section (at each node) to the surface of the cover, immediately after burial (i.e. with the line at its [as-buried seabed penetration](#as-buried-seabed-penetration)). The cover height can be either a constant value, a [variable data](Variabledata.htm) function of *covered arc length* (the arc length measured from the start of the covered section), or can be provided by a [cover height model](#cover-height-models). In general, cover resistance forces depend upon both the type and height of cover above the line.

Sometimes, you might just want to apply a cover resistance load profile that is independent of cover height, or for which the notion of cover height has no physical meaning. You can indicate this by setting the cover height to **N/A**, which informs OrcaFlex that this property is not relevant; in this case, an error will be raised if any cover height dependent data has been associated with this covered section. You might use this approach when modelling the weight of [concrete mattresses](Linetheory,Buriedlineexamples.htm#ConcreteMattress) laid over a line.

**Notes:**

| | |
|---|---|
| The definitions of cover height and as-buried seabed penetration are illustrated [diagrammatically](Linetheory,Buriedlines.htm#UpliftNomenclatureDiagram) in the associated theory topic. |
| It is possible for a single node to belong to multiple covered sections. In this case, the interactions between the cover types are ignored and the resultant resistance forces are summed. |
| In a [restart analysis](Restartanalyses.htm), the [internal history](Linetheory,Buriedlines.htm) of the cover resistance calculation will be persisted from the parent model, except in certain special [circumstances](Linetheory,Buriedlines.htm#Restarts). |

### Warn If Line Leaves Cover
Specifies whether a warning should be reported if any part of the line's outer contact surface emerges from the cover. This choice is for the line as a whole, not for each covered section individually.

**Note:** Covered sections with a cover height of N/A are always considered to cover the line.

## Cover Height Models
A cover height model allows you to specify the cover height in terms of an exact mathematical formula. It is a [Python variable data source](Pythonvariabledata.htm) with the following outputs and inputs:

### Outputs
- `H`: the cover height. This should be an ordinary number for a single-[layer](Covertypes.htm#Layers) cover type (the most common case). For cover types with more than one layer, `H` should be set to a tuple or list whose length is equal to the number of layers. Each component of `H` is the thickness of the corresponding layer, ordered from bottom to top.

### Inputs
- `s`: the *covered arc length* (the arc length measured from the start of the covered section).

More details and an example of a cover height model can be found in the associated [theory topic](Linetheory,Buriedlines.htm).

## Cross-References
- [[Linedata.md|Line data]] -- parent page; torsion inclusion
- [[Linedata,Statics.md|Line data: Statics]] -- seabed friction policy, lay azimuth
- [[Frictiontheory.md|Friction theory]] -- decoupled/coupled friction models, moments induced by friction
- [[Environment,Seabeddata.md|Environment: Seabed data]] -- seabed normal stiffness, shear stiffness, damping, nonlinear soil model
- [[Variabledata.md|Variable data]] -- used for stiffness, friction, penetration, cover height
- [[Linetypes,Frictiondata.md|Line type: Friction data]] -- underlying friction coefficients
- [[Linetypes,Contactdata.md|Line type: Contact data]] -- outer contact diameter
- [[Linetheory,Seabedtangentialresistance.md|Line theory: Seabed tangential resistance]] -- resistance profiles, unloading stiffness
- [[Linetheory,Buriedlines.md|Line theory: Buried lines]] -- cover resistance theory, nomenclature diagram
- [[Linetheory,Buriedlineexamples.md|Line theory: Buried line examples]] -- concrete mattress example
- [[Covertypes.md|Cover types]] -- cover material properties, layers
- [[Lines,Analyticcatenary.md|Lines: Analytic catenary]] -- analytic catenary friction limitation
- [[Restartanalyses.md|Restart analyses]] -- restart behaviour for cover and resistance
- [[Pythonvariabledata.md|Python variable data]] -- cover height models
- [[Generaldata,Dynamics.md|General data: Dynamics]] -- implicit integration and damping
