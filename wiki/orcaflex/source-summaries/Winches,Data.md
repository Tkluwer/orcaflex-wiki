---
title: "Winches: Data"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Winches,Data.htm"
toc_path: "Modelling, data and results|Winches"
source_hash: "b3a57021d7746b22e8897ecacfa8839c06aceacf.html"
topics: [winches, winch-data, data-form, winch-type, winch-connections, winch-wire, stage-release, simple-winches, detailed-winches]
entities_referenced: [Winch]
concepts_referenced: [object-connections, connection-coordinates, stage-release, frictionless-pulley, intermediate-connection-points, winch-wire]
related_pages: ["Winches.md", "Winches,Control.md", "Generaldata,Analysis.md"]
last_ingested: "2026-05-05"
---
# Winches: Data

## Summary

This page documents the top-level data items for the winch object in OrcaFlex: name, type (simple or detailed), connections (end points and optional intermediate points with frictionless pulleys), and release at start of stage. It describes how the massless winch wire connects multiple objects and how intermediate connections apply forces (and moments if offset) to the objects concerned. This is the entry data page for winch configuration.

## Key Content

### Name

Used to refer to the winch.

### Type

May be either **simple** or **detailed**. See winches for more details.

### Connect to object and position

The (massless) winch wire connects at least two objects, one at each end of the wire.

If more than two are specified, then the winch wire passes from the first connection point to the last via the given intermediate points. At intermediate connections, the winch wire slides freely through these points as if passing via small frictionless pulleys mounted there. The winch wire tension on either side then pulls on the intermediate points, so applying forces and (if the points are offset) moments to the objects concerned.

Each connection can be **fixed**, **anchored** or connected to another object. Each connection point has $x$, $y$ and $z$ connection coordinates that determines its initial positions.

### Release at start of stage

The winch wire can be released at the start of a given stage of the simulation, by setting this number to the stage number required. Once released the winch no longer applies any forces to the objects it connects. If no release is required, then set this item to '~'.

## Cross-References

- Winches overview (types): links to `Winches.htm#Types`
- Object connections: links to `Objectconnections.htm`
- Connection coordinates: links to `Objectconnections.htm#ConnectionCoordinates`
- Analysis stage release: links to `Generaldata,Analysis.htm#AnalysisStageRelease`
