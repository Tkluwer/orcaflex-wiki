---
title: "Rope/wire: Data"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Ropewire,Data.htm"
toc_path: "Modelling, data and results|Lines|Rope/wire"
source_hash: "pages/247014c611c6eab385f8ce16330ecadb9bfb48a9.html"
topics: [rope, wire, wizard data, nominal diameter, rope construction, nylon, polyester, polypropylene, 6x19 wire, fibre core, wire core, multiplait]
entities_referenced: [Ropewire, LineType]
concepts_referenced: [nominal diameter, rope construction types, outer diameter, drag coefficients, added mass coefficients]
related_pages: ["Ropewire.md", "Linetypewizard.md", "Linetypes,Data.md"]
last_ingested: "2026-05-05"
---
# Rope/wire: Data

## Summary
This page describes the input data required by the line type wizard to create line types representing ropes and wires. The wizard requires a rope/wire nominal diameter $d$ (from which the majority of the derived line type data are calculated as functions) and a construction type (one of five options: three synthetic fibre ropes and two wire rope types). An important warning notes that the line type outer diameter derived by the wizard is less than the nominal diameter, which affects how drag and added mass coefficients should be set.

## Key Content

### Overview

The line type wizard can create line types representing a variety of ropes and wires. The input data required consist of the following:

### Rope/Wire Nominal Diameter

The overall diameter $d$ of the rope or wire. The majority of the derived line type data are functions of this diameter.

> **Warning:** The line type outer diameter derived by the wizard is less than this nominal diameter, in order to give the correct buoyancy. You must allow for this when setting the line type drag and added mass coefficients, since these coefficients correspond to the derived line type outer diameter, not the nominal diameter.

### Construction

Can be one of:

1. Nylon (8-strand Multiplait)
2. Polyester (8-strand Multiplait)
3. Polypropylene (8-strand Multiplait)
4. 6x19 wire with fibre core (8-strand Multiplait)
5. 6x19 wire with wire core (8-strand Multiplait)

The construction affects both the mass per unit length and the strength of the line type.

## Cross-References
- Line type wizard: references [[Linetypewizard.md|line type wizard]]
- Rope/wire property derivation: references [[Ropewire.md]]
