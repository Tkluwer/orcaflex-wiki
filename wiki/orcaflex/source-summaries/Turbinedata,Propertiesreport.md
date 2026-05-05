---
title: "Turbine data: Properties report"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Turbinedata,Propertiesreport.htm"
toc_path: "Modelling, data and results|Turbines|Turbine data"
source_hash: "d363989012369355d434b62c1a9d9887883feaf7.html"
topics: [turbines, properties-report, rotor-diameter, rotor-area, weight, mass, centre-of-mass, inertia-tensor, blade-properties, segment-properties]
entities_referenced: [Turbine, Hub]
concepts_referenced: [properties report, rotor diameter, rotor area, mass moments of inertia tensor, centre of mass, blade properties, segment properties]
related_pages: ["Turbinedata.md", "Turbinedata,Hub.md", "Turbinedata,Blades.md", "Turbinedata,Bladeprofile.md", "Dataforms.md"]
last_ingested: "2026-05-05"
---
# Turbine data: Properties report

## Summary
This page describes the turbine properties report, available from the data form popup menu. It reports the rotor diameter, rotor area, total weight, total mass, centre of mass, mass moments of inertia (as a tensor through the centre of mass), per-blade properties, and per-segment properties including segmentation details, wing type, and interpolated blade profile data at each mid-segment arc length.

## Key Content

The turbine properties report is available from the popup menu on the data form. It reports:

### Diameter

The rotor diameter, given by $2\,(r + l) \cos\theta$, where $r$ is the hub radius, $l$ is the blade length and $\theta$ the pre-cone angle.

### Area

The rotor area, calculated from the rotor diameter.

### Weight

The weight of the turbine, calculated from the mass of the hub and the blades.

### Mass

The total mass of the hub and the blades.

### Centre of mass

The centre of mass, reported relative to the turbine axes.

### Mass moments of inertia

The total rotational inertia of the turbine hub and blades. This is reported as a tensor, with respect to the turbine axes, through the centre of mass.

### Blade properties

For each blade the weight, mass and centre of mass are reported. The blade centre of mass is reported relative to the blade root.

### Segment properties

Properties for each blade segment. This table includes details of segmentation, wing type, and the interpolated blade profile data at each mid-segment arc length.

## Cross-References

- [[Turbinedata.md|Turbine data]] -- parent data form
- [[Turbinedata,Hub.md|Hub data]] -- hub radius, mass, inertia
- [[Turbinedata,Blades.md|Blade data]] -- blade length and pre-cone
- [[Turbinedata,Bladeprofile.md|Blade profile]] -- interpolated profile data reported for each segment
- [[Dataforms.md|Data forms]] -- data form popup menu
