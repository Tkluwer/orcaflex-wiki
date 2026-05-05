---
title: "Line with floats: Normal drag coefficient"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linewithfloats,Normaldragcoefficient.htm"
toc_path: "Modelling, data and results|Lines|Line with floats"
source_hash: "pages/1155aaf4e022e7cfd28a6fa513a8e02c7188d9c7.html"
topics: [line with floats, normal drag coefficient, line type wizard, homogeneous pipe category, general category, isotropic drag, variable drag, Reynolds number]
entities_referenced: [LineWithFloats, LineType]
concepts_referenced: [normal drag coefficient, isotropic drag, drag area, homogeneous pipe category, general category, variable drag coefficients, Reynolds number dependency, float drag area, exposed line drag area]
related_pages: ["Linewithfloats.md", "Linewithfloats,Propertiesofbaselinetype.md", "Linewithfloats,Propertiesofthefloats.md", "Linewithfloats,Axialdragcoefficient.md", "Linetypewizard.md", "Linetypes,Data.md"]
last_ingested: "2026-05-05"
---
# Line with floats: Normal drag coefficient

## Summary
This page derives the formulae for the normal drag coefficients $\C{Dx}$ and $\C{Dy}$ that the line type wizard uses for a line with floats. The derivation decomposes the total drag force per unit length on the derived line into contributions from the floats and from the exposed part of the base line. The precise formulae depend on whether the base line type is of the homogeneous pipe category (isotropic) or the general category. The page also covers how variable drag coefficients (Reynolds number dependent) are handled.

## Key Content

### General derivation

The drag force per unit length of the derived line type when flow is normal to the line's axis in the local $x$ direction can be written:

\begin{equation} \label{fDx1}
    f_\mathrm{Dx} = \frac12 \rho\, v^2 \C{Dx} d_{\mathrm{n}l}
\end{equation}

in which the reference drag area per unit length, normal to the flow, is given by the normal drag diameter of the base line type, $d_{\mathrm{n}l}$, and where $\rho$ is the density of seawater and $v$ the magnitude of the flow velocity.

But we can also express the drag force per unit length experienced by the derived line as the sum of the drag forces experienced by the floats and those experienced by the part of the line which is not hidden by the floats:

\begin{equation} \label{fDx2}
    f_\mathrm{Dx} = f_{\mathrm{Dx}f} + f_{\mathrm{Dx}el}
\end{equation}

where $f_{\mathrm{Dx}f}$ denotes the drag forces experienced by the *floats* and $f_{\mathrm{Dx}el}$ those experienced by the *exposed* parts of the *line*.

Taking the first of these, the contribution to the total drag force from the floats is:

\begin{equation} \label{fDxf}
    f_{\mathrm{Dx}f} = \frac12 \rho\, v^2 C_{\mathrm{Dn}f} \frac{d_fl_f}{s_f}
\end{equation}

where the term $d_fl_f/s_f$ is the normal drag area of the floats.

Now, the form of the second term $f_{\mathrm{Dx}el}$ depends on the base line type category.

### Homogeneous base line type

A base line type of the [[Linetypes,Data.md|homogeneous pipe category]] has isotropic normal drag coefficient $C_{\mathrm{Dn}l}$, so the drag force contribution from the exposed line is:

\begin{equation} \label{fDxel}
    f_{\mathrm{Dx}el} = \frac12 \rho\, v^2 C_{\mathrm{Dn}l}
        \frac{d_{\mathrm{n}l} (s_f-l_f)}{s_f}
\end{equation}

in which the final term is the normal drag area of the exposed part of the line.

Substituting and equating yields the final formula for the $x$-drag coefficient of the derived line type:

\begin{equation} \label{CDx}
    \C{Dx} =
        C_{\mathrm{Dn}f} \frac{d_f l_f}{d_{\mathrm{n}l} s_f} +
        C_{\mathrm{Dn}l} \frac{(s_f-l_f)}{s_f}
\end{equation}

Now, since both the base line type and the floats are isotropic, so is the derived line type -- the right-hand side of equation (\ref{CDx}) is the same for all flow directions in the plane normal to the line axis -- so the wizard sets:

\begin{equation}
    \C{Dy} =\ \sim
\end{equation}

### General base line type

If the base line type is of the [[Linetypes,Data.md|general category]], then the normal drag coefficient is defined independently in the $x$ and $y$ directions as $C_{\mathrm{Dx}l}$ and $C_{\mathrm{Dy}l}$ respectively. Repeating the above analysis in this case gives:

\begin{equation}
    \C{Dx} =
        C_{\mathrm{Dn}f} \frac{d_f l_f}{d_{\mathrm{n}l} s_f} +
        C_{\mathrm{Dx}l} \frac{(s_f-l_f)}{s_f} \\
\end{equation}

Again, if the base line type drag coefficient is isotropic (i.e. if $C_{\mathrm{Dy}l}{=}$'~'), then so must be the drag coefficient of the derived line type, and the wizard sets:

\begin{equation}
    \C{Dy} =\ \sim
\end{equation}

If, however, the base line type value $C_{\mathrm{Dy}l}{\neq}$'~', but instead has a numerical value, then the wizard applies the formula:

\begin{equation}
    \C{Dy} =
        C_{\mathrm{Dn}f} \frac{d_f l_f}{d_{\mathrm{n}l} s_f} +
        C_{\mathrm{Dy}l} \frac{(s_f-l_f)}{s_f}
\end{equation}

The normal drag coefficient for the float, $C_{\mathrm{Dn}f}$, is always isotropic, so has the same value in all normal directions.

### Variable drag coefficients

If the base line type (of either category) has drag which varies with Reynolds number, then another variable data set is created for the drag variation with Reynolds number for the derived line type. The appropriate formula for $\C{Dx}$ and $\C{Dy}$ are applied to each of the drag coefficients defining the base variable data to populate this derived variable data set.

## Cross-References
- Line type wizard: references [[Linetypewizard.md|line type wizard]]
- Normal drag coefficients (drag & lift data): references `Linetypes,Dragliftdata.htm#LineTypeDrag`
- Line with floats overview: references [[Linewithfloats.md|line with floats]]
- Base line type properties: references [[Linewithfloats,Propertiesofbaselinetype.md]]
- Float properties: references [[Linewithfloats,Propertiesofthefloats.md]]
- Axial drag coefficient (similar derivation): references [[Linewithfloats,Axialdragcoefficient.md|axial drag coefficient]]
- Line type categories: references [[Linetypes,Data.md#LineTypeCategory]]
- Variable drag with Reynolds number: references `Linetypes,Dragliftdata.htm#DragVaryingWithRe`
