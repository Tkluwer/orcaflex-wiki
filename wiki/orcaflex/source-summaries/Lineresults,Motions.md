---
title: "Line results: Motions"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Lineresults,Motions.htm"
toc_path: "Modelling, data and results|Lines|Line results"
source_hash: "53540d8c2d9a69518ee5e7458a3ed06a0fc3d429.html"
topics: ["line", "results", "motions", "velocity", "acceleration", "node axes"]
entities_referenced: ["Line"]
concepts_referenced: ["node velocity", "node acceleration", "numerical differentiation", "log sample interval", "node axes", "free-fall acceleration", "global axes"]
related_pages: ["Linedata,Results.md", "Generaldata,Logging.md", "Coordinatesystems.md"]
last_ingested: "2026-05-05"
---
# Line results: Motions

## Summary
This page documents the motion-related results for lines, all available at nodes. Results include velocity and acceleration (both magnitude and global GX/GY/GZ components, and components relative to node axes), and acceleration relative to gravity (magnitude and components relative to node axes, representing accelerometer-equivalent readings). A critical warning is given: if velocity or acceleration are not logged directly, results are derived by numerical differentiation and accuracy depends on the log sample interval -- large intervals miss high frequencies, small intervals may lose precision.

## Key Content

### Velocity, GX velocity, GY velocity, GZ velocity, Acceleration, GX acceleration, GY acceleration, GZ acceleration
Available at nodes. The magnitude and components, with respect to global axes, of the velocity and acceleration of the node, relative to earth.

### x velocity, y velocity, z velocity, x acceleration, y acceleration, z acceleration
Available at nodes. The components, with respect to the node axes directions, of the velocity and acceleration of the node, relative to earth.

> **Warning:** If velocity or acceleration are not logged, then the corresponding results are derived by numerically differentiating the logged positions of the node with respect to time. The accuracy of the results will therefore depend on the log sample interval. If the log sample interval is large, then the results will not show higher frequency components of velocity and acceleration; if it is small, then results may be inaccurate due to loss of precision in subtraction.

### Acceleration rel. g, x acceleration rel. g, y acceleration rel. g, z acceleration rel. g
Available at nodes. The magnitude and components, with respect to the node axes directions, of the acceleration vector, $\vec{a}$, of the node, relative to the vertically downwards acceleration due to gravity, $g$. That is, these results report the vector $\vec{a} - g\vec{Z}$.

This relative acceleration can be thought of as the acceleration of the node relative to the free-falling state. This is the acceleration that would be reported by an accelerometer attached to the node (since an accelerometer reading of zero corresponds to free-falling), with its measurement directions aligned with the node axes directions.

## Cross-References
- [[Linedata,Results.md|Line data: Results]] -- velocity and acceleration logging options
- [[Generaldata,Logging.md|General data: Logging]] -- log sample interval
- [[Coordinatesystems.md|Coordinate systems]] -- node axes directions
