---
title: "Orcina licence monitor"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Orcinalicencemonitor.htm"
toc_path: "Introduction"
source_hash: "4387da080db972d6dbb067c0fe87fc048647cb06.html"
topics: [licence monitor, OLM, network licensing, FlexNet, dongle, licence tracking]
entities_referenced: []
concepts_referenced: [Orcina licence monitor, OLM, licence tracking, Distributed OrcaFlex, OrcaFlex spreadsheet, OrcFxAPI]
related_pages: [InstallingOrcaFlex.md, DistributedOrcaFlex.md]
last_ingested: "2026-05-05"
---
# Orcina licence monitor

## Summary
The Orcina licence monitor (OLM) is a service that monitors the number of OrcaFlex licences claimed on a network in real time. It also monitors other programs using the OrcFxAPI such as Distributed OrcaFlex and the OrcaFlex spreadsheet. OLM reports detailed information on each licence claimed including computer name, user name, licence provider, and modules in use.

## Key Content

### Overview
The Orcina licence monitor (OLM) is a service that monitors the number of OrcaFlex licences claimed on a network in real time. Other programs that use the OrcaFlex programming interface (OrcFxAPI) such as Distributed OrcaFlex and the OrcaFlex spreadsheet are also monitored.

### Reported Information
OLM reports information on each licence claimed, including:

1. The computer name, network address and the user name claiming the licence
2. The licence provider (dongle name or FlexNet host) and type (network or local) and the time the licence was claimed
3. Which modules are being used, and the version and location of the program which has claimed the licence. This is usually OrcaFlex, but it can also be, for example, Excel when the licence is claimed by the OrcaFlex spreadsheet.

### Availability
OLM can be downloaded from www.orcina.com/support/orcinalicencemonitor/.

## Cross-References
- [[InstallingOrcaFlex.md|Installing OrcaFlex]] -- licensing systems and diagnostics
- [[DistributedOrcaFlex.md|Distributed OrcaFlex]] -- uses OrcFxAPI and is monitored by OLM
