---
title: "Turbine data: BEM and UA"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Turbinedata,BEMandUA.htm"
toc_path: "Modelling, data and results|Turbines|Turbine data"
source_hash: "e834f8b5c10cae59024262ebf1c3bd973ec5998e.html"
topics: [turbines, BEM, blade-element-momentum, unsteady-aerodynamics, UA, induction-factors, dynamic-stall, prandtl-tip-loss, skewed-wake, dynamic-inflow]
entities_referenced: [Turbine]
concepts_referenced: [BEM method, UA model, induction factors, Prandtl tip/hub loss, skewed wake correction, dynamic inflow, tip speed ratio, dynamic stall, unsteady aerodynamics]
related_pages: ["Turbinedata.md", "Turbinedata,Blades.md", "Turbinedata,Bladeprofile.md", "Turbinetheory,Aerodynamicload.md", "Wingtypedata.md"]
last_ingested: "2026-05-05"
---
# Turbine data: BEM and UA

## Summary
This page covers the data controlling the blade element momentum (BEM) method and the unsteady aerodynamics (UA) model for wind turbines. It includes configuration of the UA model choice (Gonzalez or Minnema Pierce), induction factor calculation modes (none, axial, or axial and tangential), BEM convergence tolerance, tip speed ratio scaling bounds, and various BEM correction models: Prandtl tip and hub losses, skewed wake correction, and dynamic inflow.

## Key Content

Data to control and parametrise the UA model and BEM calculation.

### UA model

The model used to account for unsteady aerodynamics. If **none**, then the static (i.e. steady) aerofoil coefficients, as specified by the wing type coefficients, are used to determine the aerodynamic load. If **Gonzalez** or **Minnema Pierce**, the aerofoil coefficients are modified to account for unsteady effects, including dynamic stall.

UA must first be enabled for at least one wing type and the associated unsteady aerodynamics wing type data must be populated.

### Included induction

Determines the directions in which the induction factors will be calculated, using the BEM method, and applied.

- **None**: No induction factors are calculated; the relative flow velocity is determined purely from geometrical considerations.
- **Axial**: The blade element momentum method is applied to calculate the induction factors. The relative velocity perpendicular to the nominal rotor plane is modified.
- **Axial and tangential**: The relative velocity is also modified in the direction perpendicular to both the axial flow direction and the blade axis.

### Monitoring start time

Warnings will be raised if the BEM method fails to converge, or the UA model operates in flow conditions for which it might not be valid, provided the simulation time exceeds the monitoring start time. If set to '~', all BEM and UA warnings are reported regardless of simulation time. These warnings are more likely at the beginning of a simulation (rotor speed low, wind velocity ramping up). A monitoring start time sufficient to suppress early transient phase warnings is desirable.

### BEM tolerance

A non-dimensional value determining the accuracy to which the root of the residual function is found when calculating induction factors. If tolerance is increased from default, sensitivity studies are recommended. Not available if included induction is **none**.

### BEM lower bound TSR and upper bound TSR

Values of the non-dimensional tip speed ratio (TSR) between which the induction factors are smoothly scaled from zero to their full value. Below the lower bound TSR, induction factors are set to zero; above the upper bound TSR, induction factors are unmodified. The TSR bounds can be set to zero to suppress induction scaling.

### Tip loss enabled

Enables the Prandtl tip loss model in the BEM calculation. Not available if included induction is **none**.

### Hub loss enabled

Enables the Prandtl hub loss model in the BEM calculation. Not available if included induction is **none**.

### Skewed wake enabled

Enables the Pitt and Peters skewed wake model in the BEM calculation. Not available if included induction is **none**.

### Skewed wake factor

Constant used in the skewed wake correction. If the skewed wake correction is not enabled, this data is not editable. If '~', it is calculated as:

\begin{equation}
    F_{s} = \frac{15 \pi}{32}
\end{equation}

### Dynamic inflow enabled

Enables the Oye dynamic inflow model. Not available if included induction is **none**.

### Dynamic inflow tau

Parametrises the dynamic inflow model. If '~', the value is time dependent and calculated at each time step. Not available if dynamic inflow is not enabled.

## Cross-References

- [[Turbinedata.md|Turbine data]] -- parent data form
- [[Turbinedata,Blades.md|Turbine blades]] -- blade configuration
- [[Turbinedata,Bladeprofile.md|Blade profile]] -- blade geometry and structure
- [[Turbinetheory,Aerodynamicload.md|Theory: aerodynamic load]] -- BEM and UA theory details
- [[Wingtypedata.md|Wing type data]] -- wing type coefficients and UA data
