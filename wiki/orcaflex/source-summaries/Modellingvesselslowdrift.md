---
title: "Modelling vessel slow drift"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Modellingvesselslowdrift.htm"
toc_path: "Modelling, data and results|Vessels"
source_hash: "9e24883e53d4a495896b7a361512e7a92a645775.html"
topics: [modelling, vessel, slow-drift, wave-drift, QTF, damping, low-frequency, mooring]
entities_referenced: ["Vessel", "Line"]
concepts_referenced: ["slow-drift", "wave-drift-load", "first-order-wave-load", "second-order-wave-load", "QTF", "wave-drift-damping", "manoeuvring-load", "displacement-RAOs", "load-RAOs", "superimposed-motion", "primary-motion"]
related_pages: ["Vesseldata,Calculationdata.md", "Vesseltypes,RAOs.md", "Vesseltypes,Structure.md", "Vesseltypes,Stiffness,addedmassanddamping.md", "Vesseltypes,WavedriftandsumfrequencyQTFs.md", "Vesseltypes,Currentandwindloads.md", "Vesseltheory,Wavedriftandsumfrequencyloads.htm", "Vesseltheory,Manoeuvringload.htm"]
last_ingested: "2026-05-05"
---
# Modelling vessel slow drift

## Summary
This page provides comprehensive guidance on modelling vessel slow drift motion in OrcaFlex. It explains the physics of first-order and second-order wave loads, presents two high-level modelling strategies (imposed motion vs. calculated motion), and details the step-by-step configuration required for OrcaFlex to calculate slow drift. It also catalogues eight distinct damping effects that influence vessel slow drift and how each is modelled.

## Key Content

### Wave Drift Physics
When a vessel is exposed to waves, it experiences wave loads split into first order and second order terms:
- **First order terms**: Generate motion at wave frequency, modelled using RAOs to specify either displacement or load.
- **Second order terms**: Much smaller but include loads with much lower frequency -- the **wave drift loads** -- which can cause significant slow drift motions if their frequencies are close to a natural frequency of the vessel.

A common scenario: a moored vessel with low natural frequencies in surge, sway, and yaw. Low frequency wave drift loads can generate large slow drift excursions.

### Options for Modelling Slow Drift

#### Option A: Imposed Slow Drift Motion
Calculate vessel slow drift motion outside OrcaFlex and impose it on the vessel, using either:
- Time history or externally-calculated options for primary motion.
- Time history or harmonic motion options for superimposed motion.

If defined as primary motion, wave frequency motion may be superimposed on top.

#### Option B: OrcaFlex Calculates All Motion
Step-by-step configuration:

1. On the vessel form, select **6 DOF for the static analysis** so the static analysis calculates equilibrium allowing for mean wave drift load. Set primary motion to **calculated (6 DOF)**.
2. On the structure page of the vessel type form, define centre of mass, mass, and moments of inertia for the appropriate draught. On the stiffness/added mass/damping page, specify stiffness, reference origin datum position, added mass and damping matrices, and include **added mass and damping** in included effects.
3. Define QTF data on the wave drift page and include **wave drift load (2nd order)** in included effects.
4. Optionally, include **wave drift damping** to include the damping effect from variation in wave drift load with vessel low frequency velocity and current.
5. Optionally, include **manoeuvring load** for the low frequency second order potential theory manoeuvring load.
6. Optionally (and usually), include **current load** and give appropriate data for current load and yaw rate drag.
7. To apply wind load: include wind load on vessels (environment form), include **wind load** in this vessel's included effects, define wind data and wind load data.
8. To model thruster loads: include **applied load** and specify applied load data.
9. OrcaFlex will automatically include loads from any connected lines or other objects.
10. **If wave load RAO data is available (recommended)**: Use load RAOs in the vessel type, include **wave load (1st order)** in included effects, set superimposed motion to **none**. First order vessel motion is fully calculated, taking into account coupling effects between wave frequency and low frequency response.
11. **If wave load RAO data is NOT available**: Do NOT include wave load (1st order). Instead use displacement RAOs with superimposed motion set to **RAOs + harmonics** (no harmonic motion). This superimposes wave frequency motion on calculated low frequency primary motion, but does not include coupling effects. **Important:** This combination is NOT compatible with implicit integration -- you must use explicit integration.

Finally, set **primary motion is treated as** to either **low frequency** or **both low and wave frequency**. If using superimposed displacement RAOs for wave frequency, use **low frequency**. If all motion is modelled as primary motion (using wave load RAOs), use **both low and wave frequency** and specify a **dividing period** for filtering.

### Damping Effects on Vessel Slow Drift
Drag and damping loads have an important effect on vessel slow drift motions. Eight damping effects are catalogued:

1. **Hydrodynamic drag and skin friction on the vessel hull**: Modelled using the OCIMF approach plus additional yaw drag moment proportional to (low frequency yaw velocity)^2. Note: OrcaFlex does not have the dependency of yaw drag on sway velocity proposed by Wichers (1979). Wave frequency viscous damping (linear and quadratic) can be applied through other damping data.

2. **Wind drag on the vessel hull**: Aerodynamic drag due to wind and vessel velocity, modelled based on OCIMF approach.

3. **Hydrodynamic drag on risers/moorings**: Modelled by the drag force component of the Morison force on lines representing risers/moorings.

4. **Wave radiation damping**: Not usually very significant at low frequencies (asymptotic limit of wave frequency damping is zero). Can be modelled using constant or frequency-dependent damping.

5. **Wave drift damping**: Arises because wave drift loads vary with vessel velocity. Simply add it to included effects; no further data required.

6. **Manoeuvring load**: The vessel velocity gives rise to an additional second order low frequency manoeuvring load (in addition to the product of added mass and acceleration). Simply include this effect; no further data necessary.

7. **Material damping in risers/moorings**: Structural damping in the material. OrcaFlex provides Rayleigh damping (implicit integration) or target damping values (explicit integration). Triantafyllou et al concluded material damping effects are negligible.

8. **Seabed soil friction on risers/moorings**: Arising from frictional force on mooring/riser lifting off and touching down on the seabed, modelled by friction between seabed and line. Triantafyllou et al concluded the effect is negligible.

## Cross-References
- [[Vesseldata,Calculationdata.md]] -- Vessel calculation data (primary motion, included effects)
- [[Vesseltypes,RAOs.md]] -- Vessel RAO data
- [[Vesseltypes,Structure.md]] -- Vessel type structure data
- [[Vesseltypes,Stiffness,addedmassanddamping.md]] -- Vessel stiffness, added mass and damping
- [[Vesseltypes,Currentandwindloads.md]] -- Vessel current and wind loads
- [[Vesselmodellingoverview.md]] -- Vessel modelling overview
- [[Morison'sequation.md]] -- Morison's equation
- [[Dynamicanalysis,Timedomainsolution.md]] -- Time domain solution methods
- [[Lines.md]] -- Line object type
- Links to pages not yet ingested: Vesseltypes,WavedriftandsumfrequencyQTFs.htm; Vesseltheory,Wavedriftandsumfrequencyloads.htm; Vesseltheory,Manoeuvringload.htm; Vesseltheory,Impulseresponseandconvolution.htm; Vesseltheory,RAOsandphases.htm; Vesseltheory,Currentandwindloads.htm; Vesseldata,Timehistory.htm; Vesseldata,Appliedloads.htm; Vesseldata,Harmonicmotion.htm; Environment,Winddata.htm; Rayleighdamping.htm; Referencesandlinks.htm
