---
title: "Line theory: Buried lines"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linetheory,Buriedlines.htm"
toc_path: "Theory|Line theory"
source_hash: "e74d4faf72fdcc3ab6b8a2c2586dd0e0f7c71c0d.html"
topics: [line-theory, buried-lines, upheaval-buckling, cover-resistance, uplift-resistance, downward-resistance, soil-structure-interaction, pipe-ratcheting, geotechnics]
entities_referenced: [Line, Cover Type]
concepts_referenced: [upheaval-buckling, cover-resistance, uplift-resistance, downward-resistance, mobilisation, normalised-resistance, pipe-ratcheting, infill-level, cover-models, multilayer-cover-types, restarts]
related_pages: [Linetheory,Buriedlineexamples.md, Covertypes.md, Linedata,Seabed.md, Linetypes,Contactdata.md, Restartanalyses.md, Frictiontheory.md, Referencesandlinks.md, Variationmodels.md]
last_ingested: "2026-05-05"
---
# Line theory: Buried lines

## Summary
This page describes OrcaFlex's model for buried lines and upheaval buckling (UHB). UHB occurs when the cover material over a buried line provides insufficient resistance to prevent the line from bowing upwards, typically during thermal expansion/contraction cycles. OrcaFlex models cover resistance through two components: uplift resistance (preventing upheaval) and downward resistance (preventing descent through the cover). The theory covers resistance scales, normalised resistance curves, mobilisation scales, downward stiffness, ratcheting length, cover models, multilayer cover types, and restart behaviour.

## Key Content

Upheaval buckling (UHB) of a buried line occurs when its *cover* (the material under which the line is buried) provides insufficient resistance to prevent the line from bowing upwards. Such buckling tends to occur when the pipe undergoes cycles of thermal expansion and contraction during production: small upwards deformations of the pipe develop at first, and these can become reinforced over subsequent cycles, eventually leading to a catastrophic buckle. By modelling cover resistance forces, engineers may be able to add extra mitigation (such as overlaying additional [concrete mattresses](Linetheory,Buriedlineexamples.htm#ConcreteMattress)) at the points where upheaval buckling is most likely to occur.

Upheaval buckling and cover resistance forces can be modelled in OrcaFlex using line [covered sections](Linedata,Seabed.htm#CoveredSections). A covered section is an interval on the line that is considered to have been buried under a covering material whose properties are encoded in a [cover type](Covertypes.htm) object. OrcaFlex's cover resistance model comprises two distinct, but related, aspects:

1.  **Uplift resistance**, $R_\downarrow$: the magnitude of the downwards force that acts to prevent upheaval buckling.
2.  **Downward resistance**, $R_\uparrow$: the magnitude of the upwards force that prevents the pipe from descending down through the cover.

We define the total cover force (per unit length) on the line, $F$, by combining these two contributions:
\begin{equation}
    F = R_\downarrow - R_\uparrow
\end{equation}
such that $F$ is positive if the net force is downwards, and negative if the net force is upwards.

> **Note:** The model is defined on a *per unit length* basis, which means that the cover force varies with arc length along the line. In practice, this means that the model is node-based, with a different resistance acting at each node. For the purposes of this theory topic, we often refer to 'the line' for simplicity, but it should be remembered that we generally only mean one particular cross-section of the line.
>
> Since cover properties are a function of arc length, the cover above each line node moves with that node when it translates. The cover resistance always acts vertically and is a one dimensional function of the vertical separation between the line and the seabed. Motions of the node that are tangent to the seabed do not change the vertical separation and therefore do not change the value of the cover resistance.

### Uplift resistance

Line covered sections are primarily aimed at modelling lines embedded in soil (although the feature can also be used to model uplift resistance forces from other sources). There are several mechanisms by which covering soil can prevent line uplift:

1.  The line must lift the (submerged) weight of the covering soil above it.
2.  This volume of soil can only be lifted once the shearing resistance between itself and the surrounding soil has been overcome.
3.  Excess pore pressures around the line will induce suction forces.

For the present, we will work in general terms and not tie ourselves into any particular physical mechanism. The following diagram illustrates the quantities involved in OrcaFlex's uplift resistance model:

*   $D$: the *covered line diameter*. This is usually the same as the line's [outer contact diameter](Linetypes,Contactdata.htm#LineTypeOuterContactDiameter). However, for nodes that lie between two segments that have different contact diameters, the covered line diameter is chosen to be the weighted mean of the two segments' outer contact diameters (with the weights being the segment lengths).
*   $H$: the initial, as-buried [cover height](Linedata,Seabed.htm#CoverHeight) above the line, measured from the *top* of the line's cross-section (at a given node) to the surface of the cover. Cover height can vary with arc length along a line. It is specified either as a constant value, as a tabular variable data function of covered arc length, $s$, or by specifying a general formula, $H(s)$, via a [cover height model](Linedata,Seabed.htm#CoverHeightModels) (more on this [below](#cover-models-and-multilayer-cover-types)). It is also possible to set the cover height to N/A, which means that none of the parameters used in the resistance calculation depend on $H$. This can be useful if you simply want to apply an extra weight force (e.g. a [concrete mattress](Linetheory,Buriedlineexamples.htm#ConcreteMattress)), or some bespoke resistance profile, to a particular point on the line.
*   $p_\textrm{ab}$: the [as-buried seabed penetration](Linedata,Seabed.htm#AsBuriedSeabedPenetration). Setting $p_\textrm{ab}$ to ~ indicates that the line was buried in its starting position. For a standard OrcaFlex model, this will be its reset position; for a [restart](Restartanalyses.htm), it will be its position at the end of the parent analysis.
*   $z$: the instantaneous displacement of a line's current position above its as-buried position; this is referred to as the *mobilisation*.
*   $z_\textrm{max}$: the maximum value of mobilisation attained since the line was buried.

> **Warning:** If a node lies between two segments that have different [outer contact diameters](Linetypes,Contactdata.htm#LineTypeOuterContactDiameter), then the diameter used to define the underside of the line will be different from the covered line diameter, $D$, used in the cover force calculations. The former is the maximum of the two segments' outer contact diameters; the latter is their weighted mean. This policy has been chosen to match the seabed contact model when moving downwards through the cover, and also to avoid significantly overestimating the uplift resistance at such a node. The effects of this policy can be reduced by using a finer discretisation of the line.

The uplift resistance, $R_\downarrow$, is computed using the following formula:
\begin{equation}
    R_\downarrow = R_c \, r
\end{equation}
where $R_c$ is a characteristic [resistance scale](Covertypes.htm#ResistanceScale) (per unit length) and $r$ is a non-dimensional [normalised resistance](Covertypes.htm#NormalisedResistance). What follows is a high-level discussion of these quantities; specific formulae for different types of cover, along with associated demonstration models, can be found by referring to the [buried line examples](Linetheory,Buriedlineexamples.htm) topic.

#### Resistance scale (per unit length)

The [resistance scale](Covertypes.htm#ResistanceScale), $R_c$, is often set equal to the *peak resistance*, $R_p$, which is the maximum resistance to uplift (per unit length) that the soil can apply to the line. A safety factor, $f_\textrm{safety}$, can also be included by setting $R_c = f_\textrm{safety} R_p$.

$R_c$ is commonly a function of $D$ and $H$, although more complicated models exist that also have $z$-dependence. In OrcaFlex, $R_c$ can be:

1.  A constant value.
2.  A $H$-dependent tabular variable data function, $R_c(H)$.
3.  A general function of the form, $R_c(D, H, z)$, defined by a [cover load model](Covertypes.htm) (more on this [below](#cover-models-and-multilayer-cover-types)).

For example, a common DNV assumption for drained soil (see [DNVGL-RP-F114](Referencesandlinks.htm#DNVGL-RP-F114)) is:
\begin{equation}
    R_p(D, H) = \gamma' \left[ D H + \left(\frac12 - \frac{\pi}{8} \right) D^2 + f \left(H + \frac{D}{2} \right)^2 \right]
\end{equation}
where $\gamma'$ is the submerged weight of the soil (per unit volume) and $f$ is known as the *uplift resistance factor*.

#### Normalised resistance

Usually, the line must mobilise by a small amount before the full peak resistance begins to act. The *normalised resistance*, $r = R_\downarrow/R_c$, is a non-dimensionalised quantity corresponding to the proportion of the resistance scale that has been mobilised. It is defined in OrcaFlex by a tabular variable data function, $r_0(x)$, and a user-specified [unloading stiffness](Covertypes.htm#NormalisedResistance), $\lambda$. $r_0(x)$ determines how quickly the uplift resistance builds up to its maximum value following the onset of uplift; it will usually be a bilinear or trilinear curve, defined as a function of *normalised mobilisation*, $x = z/d_m$, where $d_m$ is a parameter known as the [mobilisation scale](Covertypes.htm#MobilisationScale). $\lambda$ determines what happens when the pipe descends back into the soil from its point of maximum uplift, $z_\textrm{max}$. There is no clear guidance in the literature regarding unloading. The unloading stiffness has therefore been included to provide maximum flexibility, and for consistency with the equivalent data for [seabed tangential resistance models](Linetheory,Seabedtangentialresistance.htm#UnloadingStiffness). It is envisaged that $\lambda$ will usually be set to 0 or N/A in the present upheaval buckling context.

Given $r_0(x)$ and $\lambda$, the normalised resistance, $r(x)$, is given by:
\begin{equation}
    r(x) = \begin{cases}
        r_0(x) & x \geq x_\textrm{max} \; \textrm{or} \; \lambda = \textrm{N/A} \\
        r_0(x_\textrm{max}) - \lambda (x_\textrm{max} - x) & x_\times \leq x < x_\textrm{max} \; \textrm{and} \; \lambda \neq \textrm{N/A} \\
        0 & x < x_\times \; \textrm{and} \; \lambda \neq \textrm{N/A}
    \end{cases}
\end{equation}
where $x_\textrm{max} = z_\textrm{max}/d_m$ and $x_\times = x_\textrm{max} - r_0(x_\textrm{max}) / \lambda$.

The $r_0(x)$ normalised resistance curve ramps the uplift resistance from zero to $R_c$ over a distance $d_m$. The red curve, $r(x)$, includes an unloading stiffness, $\lambda$. $r(x)$ will remain equal to $r_0(x)$ as long as the mobilisation, $x$, is monotonically increasing, but may diverge from $r_0(x)$ if $x$ ever decreases.

> **Notes:**
> *   The normalised resistance can never be negative but it can be greater than one.
> *   The normalised resistance can also be set equal to a constant value. There is no unloading in this case.

#### Mobilisation scale

The mobilisation scale, $d_m$, non-dimensionalises the $x$-axis of the normalised resistance curve, $r(x)$. It is typically set to the *peak mobilisation*, $d_p$ (the distance that the pipe must uplift by in order to mobilise the peak soil resistance), although this is not mandatory. It is commonly a function of $D$ or $H$, and varies by soil type. In OrcaFlex, $d_m$ can be:

1.  A constant value.
2.  A $H$-dependent tabular variable data function, $d_m(H)$.
3.  A general function of the form, $d_m(D, H, z)$, defined by a [cover load model](Covertypes.htm#CoverLoadModels).

For example, [Thusyanthan *et al.*, 2010](Referencesandlinks.htm#Thusyanthan2010) proposed the following equation for loose sands:
\begin{equation}
    d_m(D, H) = \frac{D}{50} \, \exp \left( \frac{H}{2D} \right)
\end{equation}

#### Limiting behaviour

There is no special handling when the top of the line leaves the defined cover. OrcaFlex will simply continue to treat the line as if it were still covered. However, OrcaFlex can [optionally report a warning](Linedata,Seabed.htm#WarnIfLineLeavesCover) if this should occur, which lets you know that the line has achieved break out. This may indicate that extra protective measures are needed to guard against upheaval buckling. The practical reason for continuing to apply cover resistance after break out is that zeroising it would result in a discontinuous force model, leading to insurmountable convergence problems. An alternative would be to ramp the cover resistance down to zero in some way, but this would be rather arbitrary. Instead, we have opted to give the user responsibility for handling this by incorporating any drop off in resistance into their cover load model. The default behaviour in OrcaFlex can be visualised as the line lifting a column of soil as it rises out of the cover, with this column forever remaining on top of the line, even after break out. You can implement alternative schemes by using a cover load model with $z$-dependence, an example of which can be found [here](Linetheory,Buriedlineexamples.htm#Wang2012).

> **Note:** No account is taken of the presence of the seabed in the uplift resistance calculation. Any residual uplift resistance will unload in the usual way when the line descends below its initial, as-buried position.

### Downward resistance

If the line is buried with a layer of cover between the bottom of the pipe and the seabed, then this will act to prevent the line from descending deeper into the cover. This can happen for any part of the line that was not in contact with the seabed when it was buried. More likely, it will be the result of the surrounding soil infilling any voids created beneath the line as it uplifts. This can introduce an asymmetry, whereby the upwards motion of a pipe during its operational phase is not matched by its downward motion during shutdown. This phenomenon is known as *pipe ratcheting* and is a major contributor to upheaval buckling: the points on a pipe where ratcheting has previously occurred are much more likely to bow upwards in subsequent operational cycles. Furthermore, the curvature at each ratcheting point tends to increase in each successive cycle, until the line eventually buckles catastrophically. The extent to which ratcheting can occur depends on the type of soil within which the line is embedded. In particular, it depends upon the critical friction angle of the covering material: fine sands are more likely to infill than sticky clays.

Two data items, [downward stiffness](Covertypes.htm#DownwardStiffness) and [ratcheting length](Covertypes.htm#RatchetingLength), control the downward resistance on a buried line.

#### Downward stiffness

The soil beneath the line is treated as an elastic solid for purposes of computing downward resistance. It can be considered as a simple spring whose stiffness is either:

1.  A constant value. This is the reaction force per unit depth of cover penetration (beneath the infill level), $q$, per unit area of contact. A value of ~ means to use the [seabed normal stiffness](Environment,Seabeddata.htm#SeabedStiffnessDamping), $k_\textrm{seabed}$, at the seabed surface (i.e. zero seabed penetration) beneath the node.
2.  A nonlinear function of downwards penetration into the cover, $q$. This is specified in terms of a [variable data](Variabledata.htm) table of reaction force per unit area of contact against depth of cover penetration.

In both cases, the resulting downward resistance (per unit contact area) can be expressed as a function $u(q)$.

#### Ratcheting length

The ratcheting length, $d_r$, controls how quickly the cover infills beneath the line during uplift. A value of infinity means that the covering material never infills, so ratcheting will not occur; a value of zero means that any void beneath the line is instantly infilled, so there will be immediate resistance to downward motion once uplift reverses. More generally, the ratcheting length can be:

1.  A constant value.
2.  A $D$-dependent tabular variable data function, $d_r(D)$.
3.  A general function of the form, $d_r(D, H, z)$, defined by a [cover load model](Covertypes.htm).

The downward resistance model is most easily described by working in terms of $b$, the height of the bottom of the pipe above the seabed. $b$ is related to the mobilisation, $z$, via:
\begin{equation}
    b = z - p_\textrm{ab}
\end{equation}
Given $u(q)$ and $d_r$, the downward resistance (per unit length), $R_\uparrow(b)$, is computed as follows:
\begin{equation}
    R_\uparrow(b) = \begin{cases}
       D \, u(q) & b < b_\textrm{infill} \; \textrm{and} \; b_\textrm{infill} > 0 \\
       0 & \textrm{otherwise}
    \end{cases}
\end{equation}
where

1.  $u(q)$ is the downward resistance (per unit contact area).
2.  $q = b_\textrm{infill} - \max(b, 0)$
3.  $b_\textrm{infill} = \max(\min(b_\textrm{max}, b_\textrm{top}) - d_r, b_\textrm{ab})$ is the $b$-value below which downward resistance is applied.
4.  $b_\textrm{max} = z_\textrm{max} - p_\textrm{ab}$ is the maximum value of $b$ thus attained.
5.  $b_\textrm{ab} = -p_\textrm{ab}$ is the as-buried $b$-value.
6.  $b_\textrm{top} = D + H - p_\textrm{ab}$ is the $b$-value of the top of the cover.

$b_\textrm{infill}$ defines the *infill level*, below which the cover will exert an upwards force. Prior to mobilisation, $b_\textrm{infill}$ will lie directly beneath the pipe (i.e. $b_\textrm{infill} = b_\textrm{ab}$); however, once mobilisation begins, $b_\textrm{infill}$ will rise as the soil to the sides of the pipe falls into the space created beneath it. $b_\textrm{infill}$ can be visualised as being dragged upwards by the pipe, a distance $d_r$ beneath its bottom edge.

The formula $b_\textrm{infill} = \max(\min(b_\textrm{max}, b_\textrm{top}) - d_r, b_\textrm{ab})$ constrains $b_\textrm{infill}$ to lie in the range $b_\textrm{ab} \leq b_\textrm{infill} \leq b_\textrm{top} - d_r$. This means:

1.  There are no voids beneath the line when it was initially buried.
2.  The infill level must be at least a distance $d_r$ beneath the top of the cover.

The expression $R_\uparrow(b)$ when $b < b_\textrm{infill}$ and $b_\textrm{infill} > 0$ is interpreted as follows:

1.  $b < b_\textrm{infill}$ means that there is no downward resistance above the infill line.
2.  $b_\textrm{infill} > 0$ means that there will be no downward resistance when the infill line is beneath the seabed (which will initially be the case for positive values of as-buried penetration, $p_\textrm{ab}$).

The formula $q = b_\textrm{infill} - \max(b, 0)$ means that the downward resistance provided by the cover is truncated once the bottom of the pipe makes contact with the seabed. This ensures that there is no double-counting between the cover and seabed downward resistance forces, resulting in a continuous force profile as the line transitions between the cover and the seabed.

### Cover models and multilayer cover types

It is possible to input bespoke formulae for $R_c$, $d_m$ and $d_r$ using a [cover load model](Covertypes.htm#CoverLoadModels); and a bespoke formula for $H$ using a [cover height model](Linedata,Seabed.htm#CoverHeightModels). Cover models are best illustrated by reading the [buried line examples](Linetheory,Buriedlineexamples.htm) topic. One scenario where you are forced to use cover models is when you have a multilayer cover model, such as the one outlined in [Thusyanthan *et al.*, 2008](Referencesandlinks.htm#Thusyanthan2008), which describes a model comprising separate backfill and rockdump layers. When you have multiple layers of cover, $H$ becomes a vector quantity, having one component per layer of the cover. This can only be achieved by defining a cover height model that returns $H$ as a tuple or list. Similarly, any cover load models must take into account that $H$ is now a Python iterable containing multiple entries. How this works in practice is best illustrated by studying the [backfill plus rockdump](Linetheory,Buriedlineexamples.htm#Thusyanthan2008) example model.

As well as having multilayer cover types, it is also possible to define multiple cover types acting in parallel at a given node. In this case, the resultant resistance forces are summed and it is assumed that there are no interactions between the different cover types. This can be useful as a way of applying additional upheaval buckling mitigation -- such as laying [concrete mattresses](Linetheory,Buriedlineexamples.htm#ConcreteMattress) over the points on the line where buckling is most likely to occur -- to an existing buried line.

### Restarts

In a [restart analysis](Restartanalyses.htm), the internal history state variables of the cover resistance calculation, $b_\textrm{ab}$ and $z_\textrm{max}$, are persisted from the parent model, even if the properties of the covering material have been changed. However, switching to use an entirely different cover type, or changing the as-buried seabed penetration, means that any existing state is discarded and the line is considered to have been freshly reburied for the purposes of the restart. The same effect can be achieved by marking the cover type reference, or the as-buried seabed penetration data, as [changed](Variationmodels.htm#VariationModelsChangeTracking) on the line data form.

## Cross-References

*   [[Linetheory,Buriedlineexamples.md|Line theory: Buried line examples]] -- demonstration examples
*   [[Covertypes.md|Cover types]] -- cover type object and properties
*   [[Linedata,Seabed.md|Line data: Seabed]] -- covered sections, cover height, as-buried penetration
*   [[Linetypes,Contactdata.md|Line types: Contact data]] -- outer contact diameter
*   [[Restartanalyses.md|Restart analyses]] -- restart behaviour
*   [[Frictiontheory.md|Friction theory]] -- Coulomb friction model
*   [[Referencesandlinks.md|References and links]] -- DNVGL-RP-F114, Thusyanthan et al., etc.
*   [[Variationmodels.md|Variation models]] -- change tracking
*   [[Linetheory,Seabedtangentialresistance.md|Line theory: Seabed tangential resistance]] -- related resistance model
*   [[Environment,Seabeddata.md|Environment: Seabed data]] -- seabed normal stiffness
*   [[Variabledata.md|Variable data]] -- variable data tables
