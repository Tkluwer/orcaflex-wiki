---
title: "Vessel data: Origin drawing"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseldata,Origindrawing.htm"
toc_path: "Modelling, data and results|Vessels|Vessel data"
source_hash: "527ca92d8529812b2d6221d3ddbfb647a985c11a.html"
topics: [vessel, origins, drawing, 3D views, visualisation, diffraction, current load, wind load]
entities_referenced: [Vessel]
concepts_referenced: [origin drawing, centre of mass, centre of buoyancy, diffraction origins, current load origin, wind load origin, other damping reference origin, RAO origin, QTF origin, stiffness reference origin]
related_pages: [Vesseldata.md, Vesseldata,Drawing.md, Preferences.md, Vesseldata,Calculationdata.md, Vesseltypes,RAOs.md, Vesseltypes,WavedriftandsumfrequencyQTFs.md, Vesseltypes,Stiffness,addedmassanddamping.md, Vesseltheory,Framesofreference.md, Vesseltypes,Otherdamping.md, Vesseltypes,Currentandwindloads.md]
last_ingested: "2026-05-05"
---
# Vessel data: Origin drawing

## Summary
This page describes the origin colours on the vessel data form, which control the colour of indicator marks drawn when origin drawing is enabled. It lists all origins that can be drawn on a vessel and the conditions under which each appears, including the centre of mass, centre of buoyancy, diffraction origins (RAO, QTF, stiffness), current and wind load origins, and the other damping reference origin.

## Key Content

### Origin colours
These data determine the colour of the indicator marks drawn when origin drawing is enabled.

The following origins are drawn:

1. Centre of mass is always drawn.
2. Centre of buoyancy is drawn when the coordinates are not set to '~'.
3. Diffraction origins are drawn when their corresponding effects are included in the calculation, as described in more detail below.
4. Current load origin is drawn when current load is included in the calculation.
5. Wind load origin is drawn when wind load is included in the calculation.
6. Other damping reference origin is drawn when other damping is included in the calculation.

### Diffraction origins
The various different diffraction data origins are usually at the same point and so are drawn in the same colour. The following diffraction data origins are drawn, when their corresponding effect is included in the calculation:

1. Displacement RAO origin and phase origin.
2. Load RAO origin and phase origin.
3. Wave drift QTF origin and phase origin.
4. Sum frequency QTF origin and phase origin.
5. Stiffness, added mass and damping reference origin.

## Cross-References
- [[Vesseldata.md]] -- vessel data form
- [[Preferences.md]] -- origin drawing preference
- [[Vesseldata,Drawing.md]] -- drawing data for the vessel
- [[Vesseldata,Calculationdata.md]] -- included effects controlling which origins are drawn
- [[Vesseltypes,RAOs.md]] -- RAO origin and phase origin
- [[Vesseltypes,WavedriftandsumfrequencyQTFs.md]] -- QTF origin and phase origin
- [[Vesseltypes,Stiffness,addedmassanddamping.md]] -- stiffness reference origin
- [[Vesseltypes,Otherdamping.md]] -- other damping reference origin
- [[Vesseltypes,Currentandwindloads.md]] -- current and wind load origins
- [[Vesseltheory,Framesofreference.md]] -- vessel axes definitions
