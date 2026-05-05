---
title: "Data files"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Datafiles.htm"
toc_path: "User interface|OrcaFlex files"
source_hash: "cab4b161970c8884b8038fba9377de7450c2b32b.html"
topics: [data-files, file-formats, binary, text, yaml, compatibility, conversion, model-persistence]
entities_referenced: [6DBuoy]
concepts_referenced: [binary-data-files, text-data-files, YAML, version-compatibility, hidden-data, inactive-data, data-file-conversion, stacked-buoys, lumped-buoys, QA, automation]
related_pages: ["Filemenu.md", "Themodel.md"]
last_ingested: "2026-05-05"
---
# Data files

## Summary
This page describes the two file formats OrcaFlex uses to save model data: binary (.dat) and YAML text (.yml). It explains the principal differences between them -- binary files have stronger version compatibility and preserve inactive/hidden data, while text files are human-readable, self-documenting, and only contain active data. The page also covers the concept of hidden data (data not currently applicable but retained internally), binary file version compatibility, text file version compatibility (including a conversion utility), and a warning about converting files that use the IncludeFile identifier.

## Key Content

### Two file formats
OrcaFlex models are saved to either binary data files (.dat) or text data files (.yml).

### Principal differences between formats

1. **Version compatibility**: Binary data files have stronger version compatibility features. Whilst we strive to achieve as much compatibility as possible for text data files across program versions, we cannot achieve the same level of compatibility as for binary data files.
2. **Active vs inactive data**: Text data files, as written by OrcaFlex, contain only data that are active in the model. For example, if implicit time integration is selected in the model then all data relating to explicit time integration are excluded from the text data file. On the other hand, binary data files contain _all_ data, active or not. The fact that the binary data file contains inactive data can be very useful and we would usually recommend that model building and development is performed using the binary data file.
3. **Manual creation**: Text data files can be created without the use of OrcaFlex, simply by entering text into a text editor. In general, we would not advocate this approach to model building. It may be a practical approach for very simple models, but more complex models are usually easier to build and inspect using the full capabilities and visualisation strengths of OrcaFlex. On the other hand, text data files can be very effective when making minor changes to existing models. Using text data files for such minor variations of existing models makes it much easier to monitor just what has been changed, for example by using standard text differencing programs.
4. **QA and automation**: Text data files are highly readable and self-documenting which makes them ideal for QA and archival purposes. Another application well suited to the use of text data files is automation.

### Hidden data
The data structure of an OrcaFlex model can be quite complex. In order to manage that complexity, OrcaFlex only shows data which is currently in use.

For example, 6D buoy data varies significantly depending on the buoy type. Lumped buoys have an abstract geometry with no defined shape, and stacked buoys (spar buoys or towed fish) have geometry defined by a stack of cylinders. OrcaFlex shows only the data that is applicable to the object in its current state. So, if the buoy is a lumped buoy, then all the data relating to the stack of cylinders is not available. Likewise, for stacked buoys, the lumped buoy properties are not available.

Even though data can be hidden, OrcaFlex still stores it internally. So, if you have defined lumped buoy properties and then change the buoy to be a stacked buoy, the lumped buoy properties that you defined are no longer shown by OrcaFlex, but OrcaFlex retains them internally. If you then switch the buoy back to being lumped, that data becomes available again, with the values that you previously specified.

Whilst OrcaFlex retains hidden data internally, hidden data is handled differently by the two data file types. Hidden data is saved to and loaded from binary data files, but is not saved to text data files.

### Binary data file program version compatibility
Binary data files have strong version compatibility features. When OrcaFlex opens a binary data file written by an earlier version of the program, it is usually able to ensure that the data are interpreted exactly as they were by previous versions. If it cannot do so, it reports an informative compatibility warning. Similarly, OrcaFlex can report informative compatibility warnings if you open a binary data file written by a later version of the program. For these reasons we recommend that you use the binary data file to transfer models between different program versions.

### Text data file program version compatibility
Text data files have weaker version compatibility features than binary data files. Text data files written by one version of OrcaFlex may not be compatible with other OrcaFlex versions. For example, text data files prepared with old program versions may not load in new program versions, or may load but be interpreted differently. This is the main reason we recommend using the binary data file for your model data and to use text data files principally for automation tasks.

#### Conversion utility
In case you do need to open text data files prepared with a different version of OrcaFlex, there is a conversion utility available from the Tools menu. The conversion process makes use of the high levels of compatibility afforded by the binary data file. The conversion process takes as input a text data file written with OrcaFlex version A, say. The output is a text data file compatible with the version that performs the conversion, version B say. The procedure is as follows:

1. A backup of the original text data file is saved to a directory named `_textdatafilebackups`.
2. Version A opens the text data file.
3. Version A saves the resulting model to a temporary file, in binary data file format.
4. Version B opens the temporary file.
5. Version B saves the resulting model in text data file format, replacing the original version.

Version B is implicitly taken to be the version of OrcaFlex that performs the conversion. To specify version A, you provide the path to the OrcFxAPI DLL for version A.

The input text data files are added to the _files_ list, either using the _add files_ button, or by drag and drop. Although the above discussion considered OrcaFlex model data files only, the conversion tool can also handle fatigue data files and OrcaWave data files.

When you are ready to perform the conversion, press the _convert_ button.

**Warning:** You should only convert text data files that specify base case models. Do not convert text data files that use the `IncludeFile` identifier. If you do convert such files, the `IncludeFile` identifier will be processed and lost.

## Cross-References
- [[Filemenu.md|File menu -- save/save as]]
- [Text data files](Textdatafiles.htm)
- [6D buoys](6Dbuoys.htm)
- [Tools menu -- convert text data files](Toolsmenu.htm#ConvertTextDataFiles)
- [Fatigue analysis -- introduction](Fatigueanalysis,Introduction.htm)
- [OrcaWave data files](https://www.orcina.com/webhelp/OrcaWave/Redirector.htm?Userinterface,OrcaWavemodelfiles.htm)
