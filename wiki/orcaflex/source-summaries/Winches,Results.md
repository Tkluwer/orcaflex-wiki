---
title: "Winches: Results"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Winches,Results.htm"
toc_path: "Modelling, data and results|Winches"
source_hash: "df7ee80642d99db34eb59909582e795596dd8a9d.html"
topics: [winches, results, tension, length, velocity, connection force]
entities_referenced: [Winch]
concepts_referenced: [winch results, winch position, tension, unstretched length, stretched length, payout velocity, azimuth, declination, connection force]
related_pages: ["Winches.md", "Winches,Data.md"]
last_ingested: "2026-05-05"
---
# Winches: Results

## Summary
This page lists and defines all results available for winch objects. Results include global position of connection points, tension, unstretched and stretched length, payout velocity, azimuth and declination angles, and connection force (magnitude and global/local components).

## Key Content

### X, Y and Z
The global coordinates of the specified winch connection point.

### Tension
The tension in the winch wire.

### Length
The unstretched length of winch wire paid out.

### Stretched Length
The stretched length of winch wire. This is the total distance between the winch connection points.

### Velocity
The rate of pay out of winch wire. Positive value means paying out, negative value means hauling in.

### Azimuth and Declination
The azimuth and declination angles of the direction of the winch wire between the final two connection points, relative to the global axes. This direction is measured from the last connection point towards the previous connection point.

Declination is in the range 0 deg to 180 deg. Range jump suppression is applied to azimuth, so values outside the range -360 deg to +360 deg might be reported.

### Connection Force
**Connection force**: the magnitude of the connection force at the specified winch connection point.

**Connection GX/GY/GZ force**: components with respect to global axes.

**Connection Lx/Ly/Lz force**: components with respect to local axes of the object to which the winch is connected.

The convention adopted is that the force reported is that applied *by* the winch *to* the object to which it is connected.

## Cross-References
- [[Winches.md|Winches]] -- winch model overview
- [[Winches,Data.md|Winch data]]
- Results,Producingresults.htm -- general results information
- Results,TimehistoryandXYgraphs.htm -- range jump suppression
