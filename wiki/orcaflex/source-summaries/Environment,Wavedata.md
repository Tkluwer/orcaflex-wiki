---
title: "Environment: Wave data"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Environment,Wavedata.htm"
toc_path: "Modelling, data and results|Environment"
source_hash: "3eda953ec20507cddc5294072610efb52b3ab4b3.html"
topics: [environment, wave data, wave trains, kinematic stretching, wave direction, wave type, wave origin, regular waves, random waves, time history waves]
entities_referenced: ["Environment"]
concepts_referenced: ["wave trains", "kinematic stretching", "wave direction", "wave types", "wave origin", "wave time origin", "Airy wave", "Dean wave", "Stokes' 5th", "cnoidal wave", "JONSWAP", "ISSC", "Ochi-Hubble", "Torsethaugen", "Gaussian swell", "response calculation", "user-specified components", "direction spreading"]
related_pages: []
last_ingested: "2026-05-05"
---
# Environment: Wave data

## Summary
This page documents the user data required to define wave conditions in OrcaFlex. It covers wave trains (their number, naming, and direction), wave types (from linear and nonlinear regular waves to various random spectra, time history, user-specified components, and response calculation), kinematic stretching methods, and wave origin/time origin parameters. It also provides guidance on choosing appropriate wave theories.

## Key Content

### Number of Wave Trains
You can define a number of different wave trains; the overall sea conditions are the superposition of all the wave trains. In most cases a single wave train is sufficient, but multiple wave trains can be used for more complex cases, such as a crossing sea with locally-generated waves in one direction and distant storm-generated swell in a different direction.

Each wave train is given a name and a direction. A wave train can be one of the following: a regular wave (with a choice of wave theory), a random wave (with a choice of spectrum), given by time history or given explicitly by a list of wave components.

### Kinematic Stretching Method
Kinematic stretching is the process of extending linear Airy wave theory to predict fluid velocity and acceleration (kinematics) at points above the mean water level. OrcaFlex offers a choice of three stretching methods: **vertical**, **Wheeler**, and **extrapolation**.

**Note:** Random waves are modelled by combining a number of linear Airy waves, so kinematic stretching also applies to random waves.

The horizontal velocity wave preview graph can be used to see the effect of the different kinematic stretching methods.

### Data for a Wave Train
The following data are common to all wave types.

#### Wave Direction
The direction in which the wave progresses, measured positive anti-clockwise from the global X-axis when viewed from above. So, for example, 0 degrees means a wave travelling in the positive $X$-direction, and 90 degrees means a wave travelling in the positive $Y$-direction.

If you are using a directional spreading spectrum then the wave direction represents the principal direction.

The direction of the first wave train is the *primary* direction; this determines the grid with which the wire-frame sea surface is drawn and the wave directions drawn with the environment axes.

#### Wave Type
Each wave train can be one of the following types:

1. **Airy**, **Dean**, **Stokes' 5th** or **cnoidal**. These are various different wave theories for regular linear (Airy) and nonlinear waves.
2. **JONSWAP**, **ISSC** (also known as Bretschneider or modified Pierson-Moskowitz), **Ochi-Hubble**, **Torsethaugen**, **Gaussian swell** or **user-defined spectrum**. These are various different spectra for random waves.
3. **Time history** allows you to specify the wave in the form of a time history.
4. **User-specified components** allows you to define the wave train as the sum of a number of sinusoidal components. This wave type gives you complete control over the wave train. It is typically used when comparing OrcaFlex results with those produced by a different program, to ensure that the sea state is identical in both.
5. **Response calculation** is a particular type of random wave with a truncated white noise spectrum, which is used for spectral response analysis. Such a spectrum has energy spread evenly over a user-defined range of frequencies.

For regular waves we recommend the **Dean wave** -- this is a nonlinear wave theory using a Fourier approximation method, suitable for all regular waves. The Airy wave theory is a simple linear wave theory that is only suitable for small waves. The cnoidal wave theory is only suitable for long waves in shallow water. The Stokes' 5th wave theory is only suitable for short waves in deep water.

If the specified wave is not suitable for the selected wave theory, OrcaFlex will give a warning or may report that the wave calculation has failed. If this happens please check that the wave theory selected is suitable.

#### Wave Origin and Wave Time Origin
Each wave train has its own spatial origin and time origin. The spatial origin is specified relative to the global origin and the time origin is the simulation time corresponding to a time value of zero from the point of view of the wave.

The wave train's data specify the wave train relative to its own origins, so you can shift a given wave train in space or time, independently of the other wave trains, by adjusting its origins.

For a regular wave train the wave time origin is the time at which a wave crest passes the wave origin. You can therefore use the origins to arrange that a wave crest passes a particular point at a particular time during the simulation.

For a random wave train, the phases of the wave components that make up the wave train are randomly distributed, but they are fixed relative to the wave time origin. You can therefore adjust the wave time origin to arrange that the simulation covers a particular timeslice of the random wave train. This can be useful for two purposes:

1. You may want to select a particularly significant event in the wave train, such as a large wave. OrcaFlex makes this easily available from the waves preview page of the environment data form.
2. You may wish to repeat a series of runs, with the same wave train data but different random phases for all the wave components. This can be done more easily by keeping the same wave train data, and giving randomly-chosen wave time origins for each run: statistically, the two methods are equivalent.

## Cross-References
- Environment,Dataforregularwaves.htm -- regular wave
- Environment,Dataforrandomwaves.htm -- random wave
- Environment,Datafortimehistorywaves.htm -- time history
- Environment,Dataforuserspecifiedwavecomponents.htm -- list of wave components
- Waves,Kinematicstretching.htm -- kinematic stretching
- Wavetheory.htm -- random waves
- Environment,Wavespreview.htm#WaveHorizontalVelocity -- horizontal velocity
- Environment,Wavespreview.htm -- waves preview
- Directionconventions.htm#DirectionConventionsDirectionHeading -- direction
- Environment,Dataforrandomwaves.htm#WaveSpreadingData -- directional spreading spectrum
- Howobjectsaredrawn.htm#DrawingSeaSurface -- sea surface drawing
- Preferences.htm#PreferencesDrawEnvironmentAxes -- draw environment axes
- Wavetheory.htm -- linear wave theory
- Waves,Nonlinearwavetheories.htm -- nonlinear waves
- Environment,DataforJONSWAPandISSCspectra.htm -- JONSWAP and ISSC
- Environment,DataforOchi-Hubblespectrum.htm -- Ochi-Hubble
- Environment,DataforTorsethaugenspectrum.htm -- Torsethaugen
- Environment,DataforGaussianswellspectrum.htm -- Gaussian swell
- Environment,Dataforuserdefinedwavespectrum.htm -- user-defined spectrum
- Environment,Datafortimehistorywaves.htm#TimeHistoryWaveData -- time history data
- Environment,Dataforresponsecalculation.htm -- response calculation
- Spectralresponseanalysis.htm -- spectral response analysis
- Waves,Deanstreamfunctiontheory.htm -- Dean wave
- Waves,Cnoidaltheory.htm -- cnoidal wave theory
- Waves,Stokes'5th.htm -- Stokes' 5th wave theory
- Waves,Rangesofapplicability.htm -- check wave theory suitability
- Coordinatesystems.htm -- global origin
