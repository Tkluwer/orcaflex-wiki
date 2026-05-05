---
title: "6D buoys: Other uses"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/6Dbuoys,Otheruses.htm"
toc_path: "Modelling, data and results|6D buoys"
source_hash: "00d97255e0f1df5ef8ab184638512d52cc8a6612.html"
topics: [6d-buoys, constraints, connections, moment-transfer, workaround, negligible-properties]
entities_referenced: [6D Buoy, Constraint, Line]
concepts_referenced: [moment transfer between lines, negligible properties, connection of line ends]
related_pages: ["6Dbuoys.md", "Constraints.md", "Lines.md", "Objectconnections.md", "Linedata.md"]
last_ingested: "2026-05-05"
---
# 6D buoys: Other uses

## Summary
This page describes historical alternative uses of 6D buoys beyond their intended purpose, such as connecting line ends together to account for moment transfer without including torsion, or providing a convenient frame of reference. It notes that these tasks are now more appropriately performed by constraint objects, which have largely superseded 6D buoys for these applications. The page also describes the "give buoy negligible properties" button used for such scenarios.

## Key Content

Historically, 6D buoys have often found uses other than their obvious intended purpose. For example, they have been used to:
- Connect two line ends together in a way that accounts for the moment transfer between the lines without either of the lines needing to include torsion.
- Provide a convenient frame of reference, where the physical properties are provided by various other model objects (usually single segment lines) connected to the buoy.

**Note**: Such tasks are usually more appropriately performed by constraint objects, which were developed specifically for these sort of applications (amongst others), and which have largely superseded 6D buoys for these tasks. You may, however, come across OrcaFlex models which still use buoys in this way.

### Give buoy negligible properties

For these sort of uses, the 6D buoy commonly needs negligible structural and hydrodynamic properties. The **give buoy negligible properties** button on the 6D buoy data form:

1. Sets the buoy type to lumped buoy
2. Does not change height, since it cannot be zero (its value is not significant anyway, since the other properties are negligible)
3. Sets all other lumped buoy properties to zero
4. Does not modify any existing wing, applied load or drawing data

## Cross-References

- [[6Dbuoys.md|6D buoys]] -- parent entity
- [[Constraints.md|Constraints]] -- the preferred alternative for these tasks
- [[Lines.md|Lines]] -- line objects
- [[Objectconnections.md|Object connections]] -- including lines connected to lines
- [[Linedata.md|Line data]] -- including torsion data
