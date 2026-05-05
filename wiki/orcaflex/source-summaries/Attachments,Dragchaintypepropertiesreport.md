---
title: "Attachments: Drag chain type properties report"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Attachments,Dragchaintypepropertiesreport.htm"
toc_path: "Modelling, data and results|Lines|Attachments"
source_hash: "28583833b8309476d8d03ae4d84392b7deabb95a.html"
topics: [attachments, drag-chains, properties-report, derived-values]
entities_referenced: [Drag chain]
concepts_referenced: [drag-chain-volume, drag-chain-weight, drag-chain-buoyancy, submerged-weight, displaced-mass, nominal-water-density]
related_pages: ["Attachments,Dragchains.md", "Attachmenttypes.md"]
last_ingested: "2026-05-05"
---
# Attachments: Drag chain type properties report

## Summary

The drag chain types properties report provides derived values for drag chain types. Available from the popup menu on the data form, it reports length, effective diameter, mass per unit length, volume, weight, buoyancy, submerged weight, mass, displaced mass, and submerged mass for each drag chain type.

## Key Content

### Length, effective diameter, mass per unit length

The data as specified on the data form.

### Volume

The drag chain's volume, $\text{length} \times \pi d^2/4$, where $d$ is the effective diameter specified on the data form.

### Weight

The force due to gravity acting on the drag chain's mass.

### Buoyancy

The weight of water displaced by the drag chain's volume, based on a nominal water density.

### Submerged weight

Weight $-$ buoyancy.

### Mass

The drag chain's mass given by length $\times$ mass per unit length.

### Displaced mass

The mass of water displaced by the drag chain's volume, based on a nominal water density.

### Submerged mass

Mass $-$ displaced mass.

## Cross-References

- [[Attachments,Dragchains.md|Attachments: Drag chains]] -- drag chain type definition and data
- [[Attachmenttypes.md|Attachment types]] -- the attachment types data form
- Dataforms.htm -- data form reference
- Environment,Seadensitydata.htm -- nominal water density definition
