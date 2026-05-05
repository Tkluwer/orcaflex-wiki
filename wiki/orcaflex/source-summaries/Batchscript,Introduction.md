---
title: "Batch script: Introduction"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Batchscript,Introduction.htm"
toc_path: "Automation|Batch script"
source_hash: "955023b0a37ed77996705c07d4d17ecc23b9a6ab.html"
topics: [automation, batch-script, script-files, legacy, variation-models]
entities_referenced: [Batch script, OrcaFlex spreadsheet]
concepts_referenced: [batch-script, variation-models, script-commands, data-modification, automated-script-generation]
related_pages: ["Batchscript,Scriptcommands.md", "Batchscript,Scriptsyntax.md", "Post-processing,OrcaFlexspreadsheet.md", "Batchscript,Automatingscriptgeneration.md", "Textdatafiles.md", "Variationmodels.md"]
last_ingested: "2026-05-05"
---
# Batch script: Introduction

## Summary
This page introduces OrcaFlex batch script files, which contain sequences of commands to read a data file, make modifications, run the modified file, and store results. Script files provide a mechanism for running systematic variations on a base data file. However, this feature is now legacy -- the preferred modern approach uses text data files (variation models). The OrcaFlex spreadsheet can automatically generate script files for regular sets of cases.

## Key Content

**Warning:** Support for batch script is maintained solely for historical reasons. The preferred way to specify variations on a base data file is to use text data files, specifically variation models. The OrcaFlex spreadsheet offers a facility to generate these text data files.

### What Batch Script Does
OrcaFlex provides facilities for running a series of variations on a base data file using a script file. The script contains:
- Commands to read a data file
- Commands to make modifications
- Commands to run the modified file and store results
- Comments

### Writing Scripts
Script files can be written using any text editor. However, it is unusual to write them manually because the OrcaFlex spreadsheet provides very productive facilities for automatically generating script files for regular sets of cases.

### Script Syntax
The syntax for script instructions is described in the next topic (Script syntax).

## Cross-References
- [[Batchscript,Scriptcommands.md|Script commands]] -- available commands
- [[Batchscript,Scriptsyntax.md|Script syntax]] -- syntax rules
- [[Post-processing,OrcaFlexspreadsheet.md|OrcaFlex spreadsheet]] -- spreadsheet with script generation
- [[Batchscript,Automatingscriptgeneration.md|Automating script generation]] -- generating scripts from spreadsheet
- [[Textdatafiles.md|Text data files]] -- the preferred modern file format
- [[Variationmodels.md|Variation models]] -- the preferred modern approach
