---
title: "Line statics"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linestatics.htm"
toc_path: "Theory|Static analysis|Line statics"
source_hash: "fae89d82d97423d15e90eb00c6d7ea26050f1aeb.html"
topics: ["statics", "line-statics", "policies", "coupled-systems", "equilibrium", "convergence"]
entities_referenced: ["Line"]
concepts_referenced: ["line-statics", "step-1-statics", "step-2-statics", "line-statics-policies", "coupled-systems", "full-statics", "unstable-equilibrium", "whole-system-statics"]
related_pages: ["Staticanalysis.md", "Linestatics,Fullstatics.md", "Linestatics,Whichmethodtouse.md", "Generaldata,Statics.md", "Linedata,Statics.md", "Linedata,Staticsconvergence.md"]
last_ingested: "2026-05-05"
---
# Line statics

## Summary
This page is the hub for OrcaFlex's line statics calculation, which is one stage of the overall statics analysis. It describes the two levels of control -- global line statics policies that govern which lines are included in each step, and per-line calculation methods for steps 1 and 2. The page explains the purpose of each policy option, the coupled systems detection for step 2, the role of step 1 as a starting shape provider for step 2, and the full statics iterative calculation. It also covers detection of unstable equilibrium and the relationship to whole system statics.

## Key Content

### Role of line statics
The line statics calculation is one stage of the overall **statics analysis** in OrcaFlex. The aim of line statics is to provide a good starting position for the final iterative stage -- **whole system statics** -- of the overall statics calculation, by determining an equilibrium configuration for all the lines in the model while all other objects are held in their initial positions.

Line statics is itself a **two-step process**, for much the same reasons: step 1 is aimed largely at providing a good starting position for the iterative step 2 calculation.

### Two levels of control
There are two levels of control over the line statics calculation:
- Global **line statics policies** govern which lines are included in each step overall.
- Each individual line has independent data defining its particular **line statics calculation methods**.

### Line statics policies

#### Step 1 policy
Of the available step 1 policies:

- **None**: Only rarely used. Skips step 1 entirely, moving to step 2 with lines in reset configuration. Not usually desirable, but in some situations it may be more productive to move straight from reset to whole system statics.
- **All lines included**: The usual choice, generally gives good results.
- **Parent lines excluded**: In some cases, particularly those involving child lines connected to parent lines, this policy gives the best results. See Orcina's detailed blog post on this subject.

#### Step 2 policy
The step 2 policies are similar to step 1. Again **none** is only used in very specific circumstances.

Systems which include lines connected together, either directly or indirectly, will usually be best solved by the **solve coupled systems** policy. Under this policy, OrcaFlex detects distinct groups of lines which are coupled together and calculates step 2 statics for each group separately. Such groups are identified by examining both the connectivity between objects and any potential stiffness terms between the degrees of freedom of the model.

For such a group, the statics **convergence parameters** for step 2 are taken to be those of the first line in the group (as listed in the model browser, viewed by types) that is **not** a child of any of the other lines in the group. This line will be the first-named in the description of the group as it appears in the statics progress window.

### Line statics calculation methods

#### Step 1 method
Step 1 calculates a configuration of the line (i.e. positions for all nodes), using the specified method. This step does **not**, in general, find a true equilibrium configuration. The primary purpose is to provide a good starting point for step 2.

Step 1 statics is carried out for all lines which require it, under the step 1 policy, **before moving on to step 2**.

#### Step 2 method
The step 2 method is either **none** or **full statics**. **Full statics** calculates the true equilibrium position of the line iteratively, starting from the configuration resulting from step 1.

If the overall step 2 policy is **solve coupled systems**, then the full statics calculation may also encompass other lines (which is why *all* eligible lines must have had their step 1 statics completed before *any* begin step 2).

If the step 2 method is **none**, then the line is simply left in the configuration found by step 1. This might not be an equilibrium position.

> **Note:** If you are having a problem with the static analysis of a particular line, and there are a lot of lines in the model, then you can make investigation of the problem easier by excluding the other lines from statics.

### Unstable equilibrium
Sometimes, line statics can find an equilibrium configuration that is **unstable**. An unstable equilibrium for a line can usually be detected by the presence of large curvature spikes on a **range graph**. Statics and dynamics results from such unstable equilibria are invalid, and you should modify your statics analysis to obtain a stable equilibrium configuration.

### Relationship to whole system statics
Remember that the line statics is only one part of the overall statics calculation, used to obtain an initial configuration for whole system statics. Even if an inappropriate choice of policy or method leads line statics to come up with a suboptimal configuration, the subsequent whole system statics will usually still converge consistently -- it may take longer and be less reliable. The line statics policies and calculation methods are primarily intended to enable the calculation of a good initial configuration to feed into whole system statics, to make statics convergence more robust and reliable, not to change the ultimate equilibrium position.

## Cross-References
- [[Staticanalysis.md|Static analysis]] -- overall statics analysis including whole system statics
- [[Linestatics,Fullstatics.md|Full statics]] -- the step 2 full statics method
- [[Linestatics,Whichmethodtouse.md|Which method to use]] -- guidance on selecting methods
- [[Generaldata,Statics.md|General data: Statics]] -- step 1 and step 2 line statics policies, whole system statics
- [[Linedata,Statics.md|Line data: Statics]] -- step 1 and step 2 method settings per line, included in statics
- [[Linedata,Staticsconvergence.md|Line data: Statics convergence]] -- convergence parameters for step 2
- [[Modelbrowser.md|Model browser]] -- line ordering for coupled systems
- [[Modelbrowserviews.md|Model browser views]] -- viewing by types
- [[Textwindows.md]] -- statics progress window
- [[Results,Rangegraphs.md|Range graphs]] -- detecting unstable equilibrium via curvature spikes
- [[Linedata.md|Line data]] -- line bottom end
