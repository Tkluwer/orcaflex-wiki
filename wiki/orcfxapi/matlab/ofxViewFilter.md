---
title: "MATLAB reference: ofxViewFilter"
product: "OrcFxAPI"
type: reference
language: "MATLAB"
signature: "ofxViewFilter"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/MATLABreference,ofxViewFilter.htm"
source_hash: "ab5fc6fcdc254b0b8fac1b176db8d97872640767.html"
topics: [matlab, view-filter, graphics]
related_functions: ["ofxModel.md"]
---
# MATLAB reference: ofxViewFilter

## Description
The class `ViewFilter` is the MATLAB interface to the view filter object. This class is used in conjunction with the `ViewParameters` object to control which components of a model are drawn.

Encapsulates: `C_CreateViewFilter`, `C_ViewFilterAddItem`, `C_DestroyViewFilter`.

The standard pattern for using a view filter object:
1. Create the filter object.
2. Call the `Add` method to define each item of the filter.
3. Assign the filter object to the `Filter` attribute of the `ViewParameters` object.

## Construction
```matlab
filter = ofxViewFilter
```
Creates a new, empty view filter object.

## Methods

### Add
```matlab
Add(propertyName, action, namePattern, typePattern)
```
The parameters are the four text values that define a view filter item.

## See Also
- [[ofxModel.md]] — model with `defaultViewParameters` using view filters
