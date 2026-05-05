---
title: "Attachments: Clump type properties report"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Attachments,Clumptypepropertiesreport.htm"
toc_path: "Modelling, data and results|Lines|Attachments"
source_hash: "2bd3e1af7d11393e7fa7d750f3683b2d195834e5.html"
topics: [attachments, clumps, properties-report, derived-values]
entities_referenced: [Clump]
concepts_referenced: [clump-weight, clump-buoyancy, submerged-weight, submerged-mass, displaced-mass, nominal-water-density]
related_pages: ["Attachments,Clumps.md", "Attachmenttypes.md"]
last_ingested: "2026-05-05"
---
# Attachments: Clump type properties report

## Summary

The clump types properties report provides derived values for clump types defined on the attachment types form. It is available from the popup menu on the data form and consists of an individual page (showing derived values for a selected clump type) and an all page (a spreadsheet with input data echoed and a properties table for all clump types).

## Key Content

### Individual page

The *individual* page reports the following derived values for a selected clump type:

#### Weight

The force due to gravity acting on the clump's mass.

#### Buoyancy

The weight of water displaced by the clump's volume, based on a nominal water density.

#### Submerged weight

Weight $-$ buoyancy.

#### Mass

The clump's mass.

#### Displaced mass

The mass of water displaced by the clump's volume, based on a nominal water density.

#### Submerged mass

Mass $-$ displaced mass.

### All page

The *all* page contains a spreadsheet with two worksheets:

1. The data sheet echoes the input data for each clump type.
2. The properties sheet presents a table containing, for each clump type, the derived values from the individual page, as described above.

## Cross-References

- [[Attachments,Clumps.md|Attachments: Clumps]] -- clump type definition and data
- [[Attachmenttypes.md|Attachment types]] -- the attachment types data form
- Dataforms.htm -- data form reference
- Environment,Seadensitydata.htm -- nominal water density definition
