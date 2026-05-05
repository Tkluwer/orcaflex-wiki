---
title: "Line data: Statics"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linedata,Statics.htm"
toc_path: "Modelling, data and results|Lines|Line data"
source_hash: "11229adef243a50a32a7098045cff09d6b9da2db.html"
topics: ["line", "statics", "static-analysis", "catenary", "friction", "seabed", "lay-azimuth", "as-laid-tension", "linedata"]
entities_referenced: ["Line"]
concepts_referenced: ["statics-analysis", "step-1-statics", "step-2-statics", "full-statics", "quick-static-method", "analytic-catenary", "catenary-method", "spline-method", "prescribed-method", "user-specified-starting-shape", "seabed-friction-policy", "as-laid-position", "lay-azimuth", "as-laid-tension", "restart-analysis"]
related_pages: ["Linedata.md", "Linestatics.md", "Staticanalysis.md", "Generaldata,Statics.md", "Linestatics,Quick.md", "Lines,Analyticcatenary.md", "Linestatics,Catenary.md", "Linestatics,Spline.md", "Linedata,Prescribedstartingshape.md", "Linestatics,Userspecifiedstartingshape.md", "Restartanalyses.md", "Variationmodels.md", "Linedata,Seabed.md", "Linetheory,Seabedtangentialresistance.md", "Allobjectsdataform.md", "Dataforms.md", "Linesetupwizard.md"]
last_ingested: "2026-05-05"
---
# Line data: Statics

## Summary
This page documents the line-specific statics analysis settings in OrcaFlex. The [line statics calculation](Linestatics.htm) is one stage of the overall [statics analysis](Staticanalysis.htm). While global [line statics policies](Generaldata,Statics.htm#LineStaticsStep1Policy) give model-wide control, each line also has its own data governing statics behaviour. Topics covered include: inclusion/exclusion from statics; choice of step 1 statics method (quick, analytic catenary, catenary, spline, prescribed, or user specified); step 2 full statics; seabed friction policy (none, as laid, restart); and the lay azimuth and as-laid tension parameters used when seabed friction is included.

## Key Content

### Included in Statics
This switch allows you to exclude a particular line from the statics analysis completely, and may be useful if, when building a model, you find a particular line is not converging. In this situation you might find it helpful to exclude all the *other* lines from statics (which you can do conveniently via the [all objects data form](Allobjectsdataform.htm)), allowing you to experiment with different statics convergence parameters for the problematic line in isolation.

**Note:** Results are not available for lines excluded from statics, and these lines have no influence on other objects in the model. The dynamic simulation will not proceed if any lines are excluded from statics: only the statics analysis is permitted.

### Step 1 Statics Method
This can be **quick**, **analytic catenary**, **catenary**, **spline**, **prescribed** or **user specified**.

- The [quick](Linestatics,Quick.htm) method provides a simple approximation that leaves the line in an approximate catenary shape, but neglects many effects that may be important, such as seabed contact and buoyancy.
- The **analytic catenary** method uses an [analytic catenary](Lines,Analyticcatenary.htm) solver to determine the shape of the line. This is more sophisticated than the **quick** method because it accounts for effects such as seabed contact and buoyancy.
- [Catenary](Linestatics,Catenary.htm) is the most commonly used method, wherein the static analysis finds the equilibrium catenary position of the line allowing for weight, buoyancy, and drag, but *not* bend stiffness or interaction with shapes.
- While the catenary method is usually effective, some systems, such as those with slack or neutrally buoyant lines, can be troublesome. For such lines you might instead choose the [spline](Linestatics,Spline.htm) solution, whereby the line is set to a 3D spline curve based on user-defined spline control points.
- The [prescribed](Linedata,Prescribedstartingshape.htm) method is most suitable for pull-in analysis: you define the starting position of the line as a sequence of straight line or curved sections on the seabed. This option cannot be used in conjunction with the **calculated from end positions** [length and end orientations](Linedata.htm#LineLengthAndEndOrientations) option.
- [User specified](Linestatics,Userspecifiedstartingshape.htm) allows you to specify the position of each node on the line. No calculations are involved, the nodes are simply placed at the given positions.

**Note:** The [line statics step 1 policy](Generaldata,Statics.htm#LineStaticsStep1Policy) governs whether or not step 1 statics is calculated. This is a global setting which applies to all lines in the model.

### Step 2 Statics Method (Full Statics)
This may be either **none** or **full statics**.

If **none** is selected then the position remains that at the end of step 1 statics.

Otherwise, the [full statics](Linestatics,Fullstatics.htm) calculation takes the result of step 1 statics as the starting shape for the line and finds an equilibrium position for the model, taking full account of bend stiffness and interaction with shapes.

**Note:** The [line statics step 2 policy](Generaldata,Statics.htm#LineStaticsStep2Policy) governs whether or not step 2 statics is calculated. This is a global setting which applies to all lines in the model.

### Seabed Friction Policy
This determines whether or not to include the effects of seabed friction on a line in the statics analysis and, if so, then how to go about applying this friction. There are three options:

1. **None:** no seabed friction will be applied to the line during the statics analysis.
2. **As laid:** with friction included there is not, in general, a unique static position for the line, since the position it adopts depends on how it was originally laid and its history since then. If friction is included then, in order to define a unique solution, we must make some assumptions about how the line was originally laid; the frictional force then acts towards this *originally laid* position. If the step 1 statics method is **prescribed**, the originally laid position is taken to be that defined by the prescribed track; if the step 1 statics method is *not* **prescribed**, the originally laid position is defined by the **lay azimuth** and **as laid tension** values.
3. **Restart:** this option is only valid when [restarting](Restartanalyses.htm) from a [parent](Variationmodels.htm#VariationModelsParentModels) simulation in which the current line was also present. In this case, the parent simulation provides a history from which to initialise the friction calculation.

**Note:** The seabed friction policy applies to all sources of seabed [tangential resistance](Linetheory,Seabedtangentialresistance.htm), not just friction. In particular, it also applies to [user-specified seabed resistance profiles](Linedata,Seabed.htm#SeabedSections).

### Lay Azimuth
This value is only used in the static analysis when seabed friction is included and the [step 1 statics method](#step-1-statics-method) is *not* **prescribed**. It then defines the position in which the line is assumed to have been originally laid and towards which friction acts. We assume about this originally laid position that:

1. The line was originally laid starting with the [bottom end](Linedata.htm#LineTopEnd) at its specified position (or at the point on the seabed directly below, if the bottom end is not on the seabed).
2. The line was then laid in the **lay azimuth** direction, leading away from the bottom end position and with the given **as laid tension**.
3. The line was laid following the profile of the seabed.
4. The [top end](Linedata.htm#LineTopEnd) was then moved slowly from that original position to its given position.

To help you set this data item, the [popup menu](Dataforms.htm#DataFormPopupMenu) for lay azimuth has a **set lay azimuth** option. Clicking this sets the lay azimuth value to be the direction from the bottom end towards the top end, based on their current positions.

**Notes:**

| | |
|---|---|
| Whilst OrcaFlex will accept any value for lay azimuth, the statics convergence routine will have increasing difficulty in finding a solution as the angle between the lay azimuth direction and the vertical plane through the line ends increases. For example, if we have a line top end at $X{=}0$, $Y{=}0$, and anchor at $X{=}100$, $Y{=}0$, we would expect trouble for a lay azimuth of 90 degrees. |
| The [line setup wizard](Linesetupwizard.htm) also uses the lay azimuth direction. |
| Lines that use the [analytic catenary](Lines,Analyticcatenary.htm) representation also use the lay azimuth direction, to determine an effective seabed slope. |

### As Laid Tension
This data item defines the effective tension with which the line was originally laid. OrcaFlex uses this to determine the as-laid node positions towards which friction acts in the static analysis. This value is therefore only used if seabed friction is included.

If the [step 1 statics method](#step-1-statics-method) is **prescribed**, then the statics friction target positions are laid out along the prescribed shape with a strain determined by the axial stiffness and this as-laid effective tension value.

If the [step 1 statics method](#step-1-statics-method) is *not* **prescribed**, then this value is used as described under **lay azimuth** above.

## Cross-References
- [[Linedata.md|Line data]] -- parent page for line data
- [[Linestatics.md|Line statics]] -- overview of line statics calculation
- [[Staticanalysis.md|Static analysis]] -- overall statics analysis framework
- [[Generaldata,Statics.md|General data: Statics]] -- global line statics policies
- [[Linestatics,Quick.md|Line statics: Quick]] -- quick statics method
- [[Lines,Analyticcatenary.md|Lines: Analytic catenary]] -- analytic catenary solver
- [[Linestatics,Catenary.md|Line statics: Catenary]] -- catenary statics method
- [[Linestatics,Spline.md|Line statics: Spline]] -- spline statics method
- [[Linedata,Prescribedstartingshape.md|Line data: Prescribed starting shape]] -- prescribed method data
- [[Linestatics,Userspecifiedstartingshape.md|Line statics: User specified starting shape]] -- user specified method
- [[Restartanalyses.md|Restart analyses]] -- restart analysis details
- [[Variationmodels.md|Variation models]] -- parent models for restarts
- [[Linedata,Seabed.md|Line data: Seabed]] -- seabed friction and resistance
- [[Linetheory,Seabedtangentialresistance.md|Line theory: Seabed tangential resistance]]
- [[Allobjectsdataform.md|All objects data form]] -- batch editing
- [[Dataforms.md|Data forms]] -- popup menu features
- [[Linesetupwizard.md|Line setup wizard]] -- uses lay azimuth
