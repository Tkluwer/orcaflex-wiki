---
title: "Batch script: Handling script errors"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Batchscript,Handlingscripterrors.htm"
toc_path: "Automation|Batch script"
source_hash: "ecc2900923368bcb86820bbdfbae2de61f0edd4b.html"
topics: [automation, batch-script, error-handling, debugging, legacy]
entities_referenced: [Batch script]
concepts_referenced: [batch-script, error-checking, data-names, variation-models]
related_pages: ["Batchscript,Introduction.md", "Automation,Batchprocessing.md", "Batchscript,Scriptcommands.md", "Batchscript,Obtainingdatanames.md"]
last_ingested: "2026-05-05"
---
# Batch script: Handling script errors

## Summary
This short page explains how to validate batch script files before running them, using the "check files" button on the OrcaFlex batch form. It highlights the critical limitation that while misspelled data names are caught, using a valid but wrong data name cannot be detected, making careful data name verification essential.

## Key Content

**Warning:** Support for batch script is maintained solely for historical reasons. The preferred way to specify variations on a base data file is to use text data files, specifically variation models. The OrcaFlex spreadsheet offers a facility to generate these text data files.

### Checking Scripts for Errors
Batch script files can easily contain errors. Before running a script as a batch job, use the **check files** button on the OrcaFlex batch form. This reads and obeys all commands except those that perform calculations or write files. It reports any errors found, including the line number.

**Warning:** If you misspell a data name in an assignment statement, check files will report an error. But if you incorrectly specify a data name which is nevertheless valid, OrcaFlex cannot detect the error. You need to be very careful that you use the correct data names for the data items you want to change.

## Cross-References
- [[Batchscript,Introduction.md|Batch script: Introduction]]
- [[Automation,Batchprocessing.md|Batch processing]] -- the batch form with check files button
- [[Batchscript,Scriptcommands.md|Script commands]]
- [[Batchscript,Obtainingdatanames.md|Obtaining data names]] -- F7 to get correct names
