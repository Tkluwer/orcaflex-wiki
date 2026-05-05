---
title: "Rope/wire: Minimum breaking loads"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Ropewire,Minimumbreakingloads.htm"
toc_path: "Modelling, data and results|Lines|Rope/wire"
source_hash: "pages/a41cb444ce701093fe9be97d77707cbd12978018.html"
topics: [rope, wire, minimum breaking load, MBL, allowable tension, nylon, polyester, polypropylene, fibre core, wire core, wet strength, dry strength]
entities_referenced: [Ropewire, LineType]
concepts_referenced: [minimum breaking load, allowable tension, least squares fitting, wet strength reduction, nylon strength loss]
related_pages: ["Ropewire.md", "Ropewire,Axialandbendingstiffness.md", "Linetypewizard.md"]
last_ingested: "2026-05-05"
---
# Rope/wire: Minimum breaking loads

## Summary
This page describes the minimum breaking load (MBL) values displayed in the line type wizard properties window for ropes and wires. These are approximate values that may be useful for setting the allowable tension of the line type. The MBL values are given as functions of nominal diameter $d$ (in metres), yielding MBL in kN, and were derived from manufacturers' catalogue data using least squares fitting. A note highlights that nylon ropes lose up to 15% of their strength when wet.

## Key Content

### Minimum Breaking Load Values

The line type wizard properties window displays approximate minimum breaking load (MBL) values for ropes and wires which may be useful in setting the allowable tension for the line type.

These MBL values are calculated as follows, where $d$ is rope/wire nominal diameter in metres and the MBL in kN:

| Rope/Wire Type | MBL (kN) |
|----------------|----------|
| nylon ropes (dry) | $163950\,d^2$ |
| nylon ropes (wet) | $139357\,d^2$ |
| polyester ropes | $170466\,d^2$ |
| polypropylene ropes | $105990\,d^2$ |
| wire ropes with fibre core | $584175\,d^2$ |
| wire ropes with wire core | $633358\,d^2$ |

These formulae were derived from manufacturer's catalogue data consisting of minimum (dry) strength against nominal diameter for each of the five rope/wire constructions. The formulae were obtained by least squares fitting and were found to give good agreement with the manufacturer's data, other than underestimating MBL for small diameter fibre ropes.

> **Note:** Nylon ropes lose some strength when wet; the formula given for wet nylon ropes is based on the manufacturer's statement that they can lose up to 15% of their (dry) strength when wet.

## Cross-References
- Line type wizard: references [[Linetypewizard.md|line type wizard]]
- Allowable tension on line types form: references `Linetypes,Limitsdata.htm#LineTypeMaxTension`
