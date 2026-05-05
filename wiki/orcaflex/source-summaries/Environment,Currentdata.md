---
title: "Environment: Current data"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Environment,Currentdata.htm"
toc_path: "Modelling, data and results|Environment"
source_hash: "e3a288a85f749851b25fec09d057861546f8a826.html"
topics: [environment, current data, current model, current ramping, vertical stretching, variation scheme, tabular current]
entities_referenced: ["Environment"]
concepts_referenced: ["current data", "multiple current data sets", "current ramping", "vertical stretching", "current model", "variation scheme", "tabular current", "Froude-Krylov", "added mass"]
related_pages: []
last_ingested: "2026-05-05"
---
# Environment: Current data

## Summary
This page documents how current conditions are specified in OrcaFlex. It covers the ability to define multiple current data sets (with only one active at a time), the two current models (variation scheme and tabular), the current ramping facility for build-up periods, and the vertical stretching option that adapts current profiles to varying seabed depth.

## Key Content

### Multiple Current Data Sets
Multiple sets of current data can be defined, although only one set of current data is *active* at any one time. This capability is intended to help when you are analysing a series of load cases with differing current data. You can define the different current data sets in the base data file and, when you generate your load case simulations, you simply set the active current to be one of the pre-defined current data sets.

#### Multiple Sets of Current Data Can Be Defined
This must be checked if you wish to define multiple sets of current data. If it is not checked then you define just a single current data set.

#### Active Current
Specifies which of the multiple current data sets is active in the model. Only available if you have enabled multiple current data sets.

To define the current data sets click on the **edit current data sets** button. This opens a separate data form where the current data sets can be defined and named.

### Data for a Single Current Data Set

#### Current Model
This setting determines how the current field is specified. The two options are **variation scheme** and **tabular**. The variation scheme model makes it quick and easy to specify simple current profiles; the tabular model is far more flexible and powerful, and allows current acceleration to be specified as well as current velocity. The current acceleration is combined with the wave acceleration for purposes of computing Froude-Krylov and added mass loads. Current acceleration is always assumed to be zero in the variation scheme model.

#### Ramped
This allows the static position to be calculated *without* the effects of current by scaling it by the ramp factor (which defaults to zero in statics and then rises to one during the build-up period of dynamics). This allows the current to be ramped up from zero to its full value. If not selected (the default), then the full current is applied in the statics calculation and throughout the subsequent simulation.

This facility to omit current effects from the statics calculation and introduce them during the build-up is useful where the current may cause lines to come into contact.

Consider, for example, the case of a flexible line to the left of a stiff pipe, with current pushing the flexible up against the pipe. The OrcaFlex static analysis does not include the effects of contact between lines, so if current were included in the static analysis then it would find a static position with the flexible line to the right of the pipe. The simulation would then start with the flexible on the wrong side of the pipe.

By setting the current to ramp during the build-up period, and including clash checking for the two lines, we overcome this difficulty. The static position excludes the effect of current and so leaves the flexible to the left of the pipe. The build-up period will then gradually introduce the current effects but will also account for the contact between the two lines.

#### Apply Vertical Stretching
For simplicity, we consider a case where the vertical variation of current is independent of horizontal position (before the option to apply vertical stretching is selected).

When vertical stretching *is* applied to this case, the vertical profile at the nominal depth is *stretched* to fit the actual water depth, as defined by the seabed shape. Accordingly, vertical stretching only has any impact when the seabed depth is not equal to the nominal depth.

The idea behind the stretching is to arrange that the current speed and direction are constant at all points on the seabed, constant at all points at the mean water level, constant at all points half way down the water column, and so on. The current theory topic describes how this is implemented.

Vertical stretching is always applied for the power law vertical variation scheme; it may be deselected in all other cases.

**Note:** Vertical stretching can also be applied in the case where there is already horizontal current variation (e.g. for a tabular current profile with $(X,Y)$ dependence). In this case, the unstretched vertical profile at $(X,Y)$ is stretched in exactly the same way as described above. This might be useful when the current data was generated under the assumption of a flat seabed.

## Cross-References
- Environment,Variationschemecurrentdata.htm -- variation scheme
- Environment,Tabularcurrentdata.htm -- tabular
- Morison'sequation.htm -- Froude-Krylov and added mass loads
- Dynamicanalysis,Ramping.htm -- ramp factor
- Currenttheory.htm#VerticalStretching -- vertical stretching implementation
- Currenttheory.htm#PowerLawCurrentMethod -- power law
- Environment,Seabeddata.htm#NominalDepth -- nominal depth
- Environment,Seabeddata.htm#SeabedShapeData -- seabed shape
