---
title: "Line results: Contact"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Lineresults,Contact.htm"
toc_path: "Modelling, data and results|Lines|Line results"
source_hash: "cb6ffda84dae7814f660435932f3832b4d033ba1.html"
topics: ["line", "results", "contact", "clearance", "clashing", "seabed", "P-y model", "covered sections"]
entities_referenced: ["Line"]
concepts_referenced: ["line clearance", "centreline clearance", "clash force", "clash impulse", "clash energy", "seabed clearance", "seabed resistance", "P-y model", "covered sections", "cover height", "solid contact", "line contact", "outer contact diameter"]
related_pages: ["Lineresults.md", "Linetheory,Clashing.md", "Attachments,Stiffeners.md", "Lines,Analyticcatenary.md", "Linedata,Statics.md", "Linedata,Results.md", "Generaldata,Logging.md", "Linedata,Seabed.md", "Seabedtheory.md", "P-ymodels,Modellingdetails.md", "Covertypes.md", "Linecontact,Modelling.md", "Linecontact,Data.md", "Linetypes,Contactdata.md", "Environment,Seabeddata.md", "Results,Lineclashingreport.md"]
last_ingested: "2026-05-05"
---
# Line results: Contact

## Summary
This comprehensive page documents all contact-related results for lines. It is organised into four major groups: Line Clearance (centreline clearance, clearance with outer diameter, horizontal/vertical clearance, whole-line clearance), Line Clashing (clash force, impulse, and energy at mid-segment points), Line Contact and Solid Contact (per-unit-length forces at nodes), Seabed Contact (seabed clearance, vertical seabed clearance, normal penetration/D, normal resistance and resistance/D, with warnings about velocity logging and containment scaling), P-y Results (deflection and resistance), and Covered Section Results (remaining cover height and total cover force). Important restrictions are noted: analytic catenary lines are excluded from clearance, stiffener/protected-line pairs are excluded, and at least 2 lines must exist for clearance results.

## Key Content

### Line clearance results

The results selection form lets you choose how to report clearances:

1. from this line to all other lines
2. from this line to a specified other line.

In the text below we refer to the other lines used in the clearance calculations as the *clearance lines*, be they all other lines or a single specified other line.

Some lines are not available for clearance results, and some pairs of lines are not considered when calculating clearance:

1. Lines which are not included in statics are not available for static state clearance results.
2. Lines which use the analytic catenary representation are not available for clearance results.
3. Clearance between a stiffener and its protected line is not considered when calculating clearance results.

In all of these cases, clearance results may still be reported, but the lines and pairs of lines listed above will not be considered when calculating these clearance results.

#### Line centreline clearance, line clearance
Available at mid-segment points and line ends. These line clearance results report shortest distances between the segment or line end and the segments of other lines in the model. These distances are the shortest distance between centrelines (**line centreline clearance**) and the shortest distance between outer edges (**line clearance**).

**Line centreline clearance** reports the centreline clearance from the selected line to the clearance lines. More precisely, the clearance reported for a segment is the shortest distance from the centreline of the segment to the centreline of any segment on the clearance lines. Note that the clearance reported therefore does not allow for the radii of the lines involved. When clearance is reported for a line end it reports the shortest distance from the centreline of the point at the end node to the centreline of any segment on the clearance lines.

**Line clearance** is similar but it reports the clearance between line outer edges, allowing for their outer contact diameters.

> **Note:** Line clearance can report negative values. This means that the segments in question are penetrating each other. If clashing is being modelled for both segments then a clash force will result from this penetration.

The line clearance results are useful for checking for clashing between lines. They are available in both range graph and time history form. The range graph, for a given period of the simulation, enables you to see *where* on the line clashing may be a problem. You can then examine the time history of line clearance for that point on the line, to see *when* closest approach occurs. You can then use the replay to determine *which* other line is coming closest.

It is sometimes worth choosing carefully which line to check for clearance. An example is checking for clashing between a single mooring line and one or more of a number of closely spaced flowlines. Let us assume that you are reporting clearances from all other lines. The clearance graphs for the flowlines will include clearance to the other flowlines, between which clashing may not be a concern. The mooring line clearance is probably more useful, since it only includes clearance to the flowlines.

Line clearance only checks against other *lines*, not against edges of vessels, buoys, etc. However you can check clearance against part of a vessel (for example) by connecting a dummy single-segment line to the vessel, spanning across the area of interest. The line clearance graphs for that dummy line will then show how close other lines come to that area of the vessel.

#### Line horizontal centreline clearance, line vertical centreline clearance
Available at mid-segment points and line ends. As above, the results selection form lets you choose to report clearances to all other lines or to a specified other line.

**Line horizontal centreline clearance** is essentially the same as centreline clearance, except that all coordinates are projected onto a horizontal plane before the calculation is performed.

**Line vertical centreline clearance** is the vertical distance between the two points that determine the horizontal clearance. Positive values mean that this line is above the other lines. Negative values mean that this line is below the other lines.

> **Notes:**
> - For mid-segment result points the segment used is the one containing the selected arc length.
> - Line clearance results are only available if there are at least 2 lines in the model.

> **Warning:** For complex models, building and updating clearance graphs can be slow. Having "live" clearance graphs open while a simulation is running can significantly slow down the calculation.

### Whole line clearance results

The above clearance results can also be reported for the whole line as opposed to at a specific point on the line. Consequently the selected position on the line is ignored for whole line clearance results. Because whole line clearance results consider the entire line, they are not available as range graphs.

#### Whole line centreline clearance, whole line clearance, whole line horizontal centreline clearance
**Whole line centreline clearance** reports the minimum, taken over all points on the line, of **line centreline clearance**. **Whole line clearance** and **whole line horizontal centreline clearance** are defined analogously.

#### Whole line vertical centreline clearance
The vertical distance between the two points that determine the whole line horizontal centreline clearance. Positive values mean that this line is above the other lines. Negative values mean that this line is below the other lines.

### Line clashing results

> **Note:** In addition to the results documented here, OrcaFlex also provides a line clashing report.

Clashing results are only available if clash checking has been included for the lines concerned.

#### Line clash force
Available at mid-segment points. The magnitude of the clash force between this segment and other lines.

Line clash force is reported for the segment containing the selected arc length. Results are available in the form of time histories and range graphs. If multiple clashes occur simultaneously on the same segment then the value reported is the magnitude of the vector sum of the clash forces involved.

#### Line clash impulse
Available at mid-segment points. The integral of line clash force with respect to time.

#### Line clash energy
Available at mid-segment points. Clash energy is calculated by integrating the magnitude of clash force with respect to depth of penetration. The contact between two segments is represented by a notional spring-damper; the clash energy then is the potential energy stored in the spring-damper.

If multiple clashes occur simultaneously on the same segment then the value reported is the sum of all individual clash energies between this segment and other segments.

### Line contact results

#### Line contact force, Line contact x force, line contact y force, line contact z force
Available at nodes. **Line contact force** is the magnitude of the total force per unit length, due to line contact with any of the lines in the model with which the selected line has a line contact relationship. **Line contact x force**, **line contact y force** and **line contact z force** are the components of that line contact force in the axes directions of the node at the result point.

### Solid contact results

#### Solid contact force
Available at nodes. The magnitude of the total force per unit length, due to contact with any of the elastic solids in the model.

### Seabed contact results

#### Seabed clearance
Available at nodes. The clearance is the shortest distance between the node at the result point and any point on the seabed, allowing for the outer contact diameter. A negative value indicates that the node is in contact with the seabed.

This result is not available for 3D seabeds because, for that case, it is difficult to calculate. Instead you should use the vertical seabed clearance result.

#### Vertical seabed clearance
Available at nodes. The clearance is the vertical distance between the node at the result point and the seabed, allowing for the outer contact diameter. A negative value indicates that the node is in contact with the seabed.

#### Seabed normal penetration/D
Available at nodes. The component of seabed penetration normal to the seabed, divided by the outer contact diameter.

#### Seabed normal resistance, seabed normal resistance/D
Available at nodes. **Seabed normal resistance** is the component of seabed resistance normal to the seabed, where seabed resistance means the seabed reaction force per unit length of line. **Seabed normal resistance/D** is the seabed normal resistance divided by the outer contact diameter.

The forces due to both seabed stiffness and seabed damping are included.

> **Warnings:**
> - The reported damping force depends upon node velocity. If this is derived by numerically differentiating the logged positions of the node with respect to time, the accuracy of the results will depend on the log sample interval.
> - Seabed resistance results from interaction with a linear seabed are reported without taking into account possible containment arising from participation in line contact.

#### P-y deflection, P-y resistance
Available at nodes. The magnitude of deflection and resistance of the P-y model at the node.

### Covered section results
These results are only present if the line has covered sections.

#### Remaining cover height
The instantaneous cover height remaining above the line. This is the remaining thickness of the covering material (cover type) between the top edge of the line and the top of the covering material, when the line is in its *current* position. It can never exceed the initial cover height, nor can it ever be negative. When it reaches zero it means that the line is no longer buried.

> **Notes:**
> - Some covered sections can have N/A for their cover height, meaning that the cover height is not relevant. If this is the case, then zero will be reported for the cover height result. Similarly, we also report zero cover height at arc lengths on the line that do not lie within a covered section.
> - Some cover types can have multiple layers. If this is the case, then the remaining cover height is reported as the sum over all layers.
> - Some nodes can be buried under multiple covered sections simultaneously. If this is the case, then the remaining cover height at a node is taken to be the maximum (excluding any covered sections for which the cover height has been set to N/A) over all the covered sections to which the node belongs.

#### Total cover force
The force (per unit length) applied to the line by its covered sections. A positive force means that the cover is pushing the line downwards; a negative force means that the cover is pushing the line upwards.

> **Note:** Some nodes can be buried under multiple covered sections simultaneously. If this is the case, then the cover force at a node is taken to be the sum over all the covered sections to which the node belongs.

## Cross-References
- [[Linetheory,Clashing.md|Line theory: Clashing]] -- clash force model
- [[Attachments,Stiffeners.md|Stiffeners]] -- exclusion from clearance
- [[Lines,Analyticcatenary.md|Lines: Analytic catenary]] -- exclusion from clearance
- [[Linedata,Statics.md|Line data: Statics]] -- included in statics
- [[Linedata,Results.md|Line data: Results]] -- velocity logging accuracy
- [[Linedata,Seabed.md|Line data: Seabed]] -- covered sections and seabed sections
- [[Seabedtheory.md|Seabed theory]] -- seabed stiffness and damping
- [[P-ymodels,Modellingdetails.md|P-y models: Modelling details]] -- P-y deflection and resistance
- [[Covertypes.md|Cover types]] -- cover layers
- [[Linecontact,Modelling.md|Line contact: Modelling]] -- containment scaling
- [[Linecontact,Data.md|Line contact: Data]] -- line contact relationships
- [[Linetypes,Contactdata.md|Line types: Contact data]] -- outer contact diameter
- [[Environment,Seabeddata.md|Environment: Seabed data]] -- 3D seabeds and elastic model
- [[Results,Lineclashingreport.md|Results: Line clashing report]] -- line clashing report
