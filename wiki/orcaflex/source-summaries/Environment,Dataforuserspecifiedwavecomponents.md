---
title: "Environment: Data for user specified wave components"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Environment,Dataforuserspecifiedwavecomponents.htm"
toc_path: "Modelling, data and results|Environment"
source_hash: "88c1928e5a03e4b2d84d2d6852c48d1bbd837580.html"
topics: [environment, waves, user-specified components, sinusoidal components, wave train, amplitude, frequency, period, phase lag, randomise phases]
entities_referenced: ["Environment"]
concepts_referenced: ["user specified wave components", "sinusoidal components", "wave amplitude", "wave frequency", "wave period", "phase lag", "wave time origin", "randomise phases"]
related_pages: ["orcflex/source-summaries/Environment,Wavedata.md", "orcflex/source-summaries/Wavetheory.md"]
last_ingested: "2026-05-05"
---
# Environment: Data for user specified wave components

## Summary
The user-specified components wave type gives complete control over a wave train by defining it as the sum of explicitly given sinusoidal components. Each component is defined by its frequency or period (linked by period = 1/frequency), amplitude (half the peak-to-trough height), and phase lag relative to the wave time origin. A randomise phases button is available to generate random phase values for all components. This wave type is typically used when comparing OrcaFlex results with those from other programs, ensuring identical sea states.

## Key Content

The **user specified components** wave type allows you to define the wave train as the sum of a number of given sinusoidal components. For each component you give:

### Frequency or period

You may specify either one of these -- the other is automatically updated using the relationship period = 1 / frequency.

### Amplitude

The single amplitude of the component -- that is, half the peak to trough height.

### Phase lag

The phase lag relative to the wave time origin.

The **randomise phases** button will generate a random phase value for each component, replacing all the existing data.

## Cross-References
- [[Environment,Wavedata.md|Environment: Wave data]] -- wave train, wave time origin
- [[Wavetheory.md|Wave theory]] -- linear superposition of components
