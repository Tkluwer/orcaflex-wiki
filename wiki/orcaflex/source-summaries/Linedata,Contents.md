---
title: "Line data: Contents"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linedata,Contents.htm"
toc_path: "Modelling, data and results|Lines|Line data"
source_hash: "c897b8fa577eb864759e68ccfeabcc372d8aa9d2.html"
topics: ["line", "contents", "internal-fluid", "slug-flow", "tabular-contents", "pressure", "density", "flow-rate", "linedata"]
entities_referenced: ["Line", "LineType"]
concepts_referenced: ["contents-method", "uniform-contents", "free-flooding", "slug-flow", "tabular-contents", "axial-contents-inertia", "contents-temperature", "contents-pressure", "reference-z-level", "gauge-pressure", "mass-flow-rate", "centrifugal-force", "coriolis-force", "slug-flow-pattern", "flow-velocity", "contents-density", "tabular-interpolation", "complete-grid", "ditto-value", "propagated-interpolation", "time-origin", "nominal-contents-density"]
related_pages: ["Linedata.md", "Linedata,Structure.md", "Linetheory,Linepressureeffects.md", "Linetheory,Contentsfloweffects.md", "Variabledata.md", "Linedata,Drawing.md", "Results,Rangegraphs.md", "Lineresults,Contents.md", "Modelstates.md", "Coordinatesystems.md", "Relativepaths.md", "Linetypes,Structuredata.md"]
last_ingested: "2026-05-05"
---
# Line data: Contents

## Summary
This page documents the internal contents modelling options for OrcaFlex lines. Four contents methods are available: uniform (entire line filled with constant-density fluid), free-flooding (filled with seawater up to the instantaneous water surface), slug flow (spatial and temporal variation of contents density with flowing patterns), and tabular (general function of time and/or arc length for density, temperature, pressure, flow rate, and flow velocity). The page also covers the include-axial-contents-inertia option, contents temperature and pressure (with reference Z level for uniform and slug flow), uniform contents parameters (density and mass flow rate), slug flow data (flow velocity, density between slugs, contents pattern definition), and the comprehensive tabular contents system (data source, interpolation methods -- including the sophisticated propagated interpolation scheme, time origin, and nominal density for reset-state visualisation).

## Key Content

### Contents Method
Four methods of modelling contents are available:

1. **Uniform** means that the entire line is assumed to be filled with contents of a uniform density.
2. **Free-flooding** results in the line being filled with sea water, up to the instantaneous water surface.
3. **Slug flow** allows for spatial and temporal variation of contents. The contents flow velocity can also vary with time.
4. **Tabular** allows for the general specification of contents as a function of arc length and/or time.

### Include Axial Contents Inertia
This option allows the axial component of *translational* inertia due to contents to be excluded from the analysis. Typically, the contents axial translational inertia *should* be included -- for a line with capped ends, for example, since in that case the contents must follow all translational motion of the line, including its axial motion. But the contents axial translational inertia would *not* be included in the analysis of a line with free-flooding contents, such as a drilling riser in emergency disconnect mode.

The lateral components of contents inertia, both translational and rotational, are always included, i.e. about axes normal to the line's axis. This option determines whether or not the radially offset contribution to the content's lateral rotational inertia is to be included. The axial component of *rotational* inertia of the contents is always excluded, since the contents are assumed to not have to follow any twisting motion of the line.

### Contents Temperature
The **contents temperature** specifies the internal temperature of the line. It is used, along with the [contents pressure](#contents-pressure-and-reference-z-level), as an input when computing an expansion factor from a line type [expansion table](Linedata,Structure.htm#LineExpansionFactor). There is no need to specify a contents temperature unless expansion tables are being used. If they are not, then this data can be set to ~ (meaning "not in use").

### Contents Pressure and Reference Z Level
The **contents pressure** specifies the internal pressure in the line at the given **reference Z level** (relative to [global axes](Coordinatesystems.htm)). The internal pressure at this Z level is assumed to remain constant throughout the simulation. The [internal pressure at other levels](Linetheory,Linepressureeffects.htm) is calculated allowing for the static pressure head due to differences in Z level. For slug flow the static pressure head is calculated using a *constant* contents density which takes account of the mean density over the slug flow contents pattern.

All pressures in OrcaFlex are gauge pressures, not absolute pressures. That is, they are relative to atmospheric pressure and so can be as low as -1 atmosphere (-101.3 kPa).

The reference Z level may be set to '~', to represent the Z level of the [top end](Linedata.htm#LineTopEnd) of the line in the [reset state](Modelstates.htm#ModelStatesReset).

**Note:** Contents temperature, pressure and reference Z level are only available for the uniform and slug flow contents methods.

## Uniform Contents

### Contents Density
Each section of the line is assumed to be full of contents of the given density; the mass of each section is increased accordingly.

### Flow Rate
The rate of flow of mass through the line, used to calculate the [centrifugal and Coriolis](Linetheory,Contentsfloweffects.htm) forces due to flow of fluid in the line. Positive values mean flow from end A towards end B, negative means from end B towards end A. To convert between mass flow rate, volume flow rate and flow velocity use the simple formulae:

$$\begin{aligned}
    \text{Volume flow rate} &= \text{Mass flow rate} / \rho \\
    \text{Flow velocity} &= \text{Volume flow rate} / A
\end{aligned}$$

where $\rho$ is the contents density and $A$ is the internal cross sectional area.

## Slug Flow

The slug flow data allow you to define variation of contents density along the arc length of the line. This *pattern* of contents can also progress along the line over time. The resulting variation in mass, weight and [centrifugal and Coriolis](Linetheory,Contentsfloweffects.htm) forces are all accounted for.

### Flow Velocity
The velocity at which the contents pattern flows along the line. This value may be constant, or can [vary](Variabledata.htm) with simulation time. Positive values mean flow from end A towards end B, negative means from end B towards end A.

A flow velocity value of zero may be used to represent spatial contents variation with no temporal variation. A variable flow velocity can be used to model, for example, the flow of contents out of a drilling riser in emergency disconnect mode.

**Note:** There is no need to ramp flow velocity at the beginning of dynamics -- in fact it is better to include the fluid flow in the statics calculation because this removes undesirable transients during the dynamic analysis. Therefore, if you wish to model a constant flow rate, you should simply set the flow velocity to be that constant value.

### Density Between Slugs
The contents density for sections of the line that fall in between slugs.

### Slug Flow Contents Pattern
The spatial variation of contents density, i.e. the contents pattern, is specified in a table in which each row defines a group containing a **number** of identical slugs, characterised by their **density** and **length**, together with the **distance between slugs**.

In addition, each group has a **reference point**, an arc length which can be relative to either end of the line, and the **simulation time** at which the first slug in the group reaches that reference point. If the flow velocity is zero, then instead we adopt the convention that the group of slugs covers arc lengths (measured from end A) beyond the reference point. For example, if the flow velocity is zero and you have a single slug with length $l$ and reference point at end A, then the slug will stretch between arc lengths 0 and $l$.

Simple repeating patterns of slugs can easily be modelled with a single row in the table. For irregular patterns, you can model each individual slug with a row in the table. Use [range graphs](Results,Rangegraphs.htm) of [contents density](Lineresults,Contents.htm#LineResultsContentsDensity) to check that your data correspond to your desired pattern of slugs.

### Drawing
The data which control the drawing, or not, of the slug flow within the line, are on the [drawing](Linedata,Drawing.htm) page of the line data form.

## Tabular Contents

With this contents method you can specify the contents of a line as a general function of time and/or arc length. Each row in the tabular contents table consists of the following independent variables:

- **Time**, $t$.
- **Arc length**, $s$.

and dependent variables:

- **Density**, $\rho$.
- **Temperature**, $T$.
- **(Gauge) pressure**, $P$.
- **(Mass) flow rate**, $\dot{m}$.
- **Flow velocity**, $v$.

**Notes:**

| | |
|---|---|
| Positive values of flow rate and flow velocity mean flow from end A towards end B, negative means from end B towards end A. |
| There is no equivalent of the reference Z level for the tabular contents method. The notion of a reference Z level is meaningless when the pressure is specified as a function of time and arc length. |
| It would be possible for OrcaFlex to infer the flow velocity, $v$, from the mass flow rate, $\dot{m}$, or vice versa, using the density, $\rho$, and the cross-sectional area of the line, $A$. However, this would rely on the discretised model of the line for the cross-section, which may lose accuracy. Instead, we insist that the user supplies both quantities independently. |

A strict requirement is that the data form a *complete* (but not necessarily uniform) grid over the independent variables. If there are $M$ distinct values of $t$ specified, and $N$ distinct values of $s$, then the complete grid requirement means that there must be exactly $M \times N$ rows of data specified, one for each possible $(t, s)$ pair. OrcaFlex will raise an error if this requirement is not satisfied.

The tabular data defines the line contents for any general $(t, s)$ via interpolation between the specified data values.

Whilst the table allows contents to be specified in terms of both $t$ and $s$, it can also be used to specify contents that depend upon just $t$ (i.e. no $s$-dependence) or just $s$ (i.e. no $t$-dependence). This is achieved by setting the independent variable you wish to eliminate to a special value of N/A. This tells OrcaFlex that there is no dependence on this variable.

**Note:** If one entry in an independent column is set to N/A, then all other values in the same column must also be set to N/A.

You might only require a subset of the dependent columns to be full functions of the independent variables. The remaining columns might only depend on one of the independent variables, or might be constant. To avoid having to repeatedly specify the same values on multiple rows of the table, a special value of ditto (") is permitted. This effectively says to *use the value from the row above*. If the row above is also ditto, then OrcaFlex will look at the row above that, and so on and so forth until it finds a non-ditto value.

**Note:** A value of ditto is not permitted in the first row of the tabular contents data.

Ditto values are also permitted in the $t$ and $s$ columns. This can be useful as a way to demarcate the various sections of the table when it is a function of both $t$ and $s$. For instance, if there are $M$ $t$ values and $N$ $s$ values, then you might specify this as $M$ blocks of $N$ rows, where the $t$ value is fixed in each block (with the $s$ data cycling through the $N$ distinct values). Specifying a time of ditto for all but the first row of each block can make the table much easier to scan by eye (since there will be $N\!-\!1$ ditto values within each block).

### Data Source
The tabular data can be specified either in an *internal* table or in an *external* file.

If an external file is used you must specify the name of the file. You can give either its full path or a [relative path](Relativepaths.htm). The file itself must be a text file containing the data in the same layout as the internal table. The columns must appear in the same order as the data in the internal table, and can be separated by spaces or tabs. Each line of the file represents one row of data. You must ensure that the data in the file has the same units as the OrcaFlex model which uses it. The file must not contain any header or footer rows. The *preview* button on the data form can be used to check that the data is interpreted as you intend.

For very large tables it can be awkward and slow to work with the data internally, and so an external file may be more effective. Another scenario where an external file might be preferred is when the data are used in multiple different models, e.g. a chain of restarts.

The data are interpreted identically, irrespective of whether they are internal or external.

### Interpolation
If the tabular contents data has only $t$-dependence, with each row of the table having the same $s$ value (either a single real value or N/A), then OrcaFlex will linearly interpolate the dependent data ($\rho$, $T$, $P$, $\dot{m}$, $v$) between the user-specified $t$ values. Outside the range of the user-specified $t$ values, a policy of *truncation* is adopted: OrcaFlex will not extrapolate and instead truncate $t$ to be equal to the first or last user-specified value, as appropriate.

If the tabular contents data has only $s$-dependence and each $t$ value has been set to N/A, then OrcaFlex will linearly interpolate the dependent data between the user-specified $s$ values. Once again, a policy of truncation is adopted outside of the user-specified $s$ values.

If the tabular contents data has $s$-dependence, with either $t$-dependence or a single real value of $t$ that is not equal to N/A, then a more complicated interpolation scheme is employed. The page describes a *propagated* interpolation scheme that avoids the shortcomings of standard linear interpolation between time slices. Standard linear interpolation would fail to capture propagating slug patterns correctly (producing two isolated standing waves instead of a single propagating one). Instead, OrcaFlex linearly interpolates between the *forwards propagated* profile and the *backwards propagated* profile:

$$\rho(t, s) = (1 - \lambda) \rho_i^+(t, s) + \lambda \rho_{i+1}^-(t, s) \qquad \textrm{for} \; \, t_i \leq t \lt t_{i+1}$$

where $\lambda = (t - t_i) / (t_{i+1} - t_i)$ (with $\lambda = 1$ for $t \lt t_1$ and $\lambda = 0$ for $t \geq t_M$). The propagated profiles shift the abscissa values by $v (t - t_i)$, using the flow velocity values from the table.

This propagating interpolation scheme guarantees continuity of the dependent variables across all values of $t$ and $s$.

### Time Origin
Specifies the simulation time corresponding to a time value of zero in the contents table.

### Nominal Contents Density
This data is only used to compute the shape of the line when the model is in [reset state](Modelstates.htm#ModelStatesReset). It has no effect on the calculation itself; it is purely cosmetic for the purposes of drawing the line in the [3D view](3Dviews.htm) and compiling its [properties report](Linedata,Propertiesreport.htm). This is necessary because the main tabular contents data cannot be used until it has been validated and processed, which happens at the start of the analysis.

The nominal contents density should be chosen to be a representative value for the density of the contents within the line at the start of analysis.

## Cross-References
- [[Linedata.md|Line data]] -- parent page for line data
- [[Linedata,Structure.md|Line data: Structure]] -- expansion factor/expansion table
- [[Linetheory,Linepressureeffects.md|Line theory: Line pressure effects]] -- internal pressure at other levels
- [[Linetheory,Contentsfloweffects.md|Line theory: Contents flow effects]] -- centrifugal and Coriolis forces
- [[Variabledata.md|Variable data]] -- time-varying flow velocity
- [[Linedata,Drawing.md|Line data: Drawing]] -- slug flow drawing controls
- [[Results,Rangegraphs.md|Results: Range graphs]] -- checking slug patterns
- [[Lineresults,Contents.md|Line results: Contents]] -- contents density results
- [[Modelstates.md|Model states]] -- reset state
- [[Coordinatesystems.md|Coordinate systems]] -- global axes
- [[Relativepaths.md|Relative paths]] -- external file paths
