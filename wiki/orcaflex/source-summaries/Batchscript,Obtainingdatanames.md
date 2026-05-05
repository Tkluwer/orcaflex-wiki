---
title: "Batch script: Obtaining data names"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Batchscript,Obtainingdatanames.htm"
toc_path: "Automation|Batch script"
source_hash: "ddb8b1d7b4d0209e79ebac8cf1dcee4f59f4a378.html"
topics: [automation, batch-script, data-names, reference, legacy]
entities_referenced: [Batch script]
concepts_referenced: [data-names, batch-script, table-indices, variation-models]
related_pages: ["Batchscript,Introduction.md", "Batchscript,Scriptcommands.md", "Batchscript,Examplesofsettingdata.md"]
last_ingested: "2026-05-05"
---
# Batch script: Obtaining data names

## Summary
This page explains how to discover the internal data names used in batch script assignment commands. Each OrcaFlex data item has a name based on its corresponding label on the data form. The name can be obtained by opening the data form, selecting the data item, and pressing F7 (or right-clicking and selecting "data names"). For table data, the form displays all column names and suffixes with `[]` when an index is required.

## Key Content

**Warning:** Support for batch script is maintained solely for historical reasons. The preferred way to specify variations on a base data file is to use text data files, specifically variation models. The OrcaFlex spreadsheet offers a facility to generate these text data files.

### Finding Data Names
Each OrcaFlex data item has its own name used to specify it in a script file. Names are based on the corresponding labels used on the data form. To find the name of a data item:
1. Open the appropriate data form
2. Select the data item
3. Open the popup menu (e.g., right click) and select **data names** (or press F7)

The form displays the name of the selected data item, which can be selected and copied directly into a batch script.

### Table Data Names
If the data item is in a table (or group) of data items, the data names form displays the names of ALL data items in the table, with different columns each having their own names listed in column order.

If the data item is in a table with multiple rows, the data name is suffixed with `[]` to indicate that an index must be added to specify which row. The index is always 1-based.

## Cross-References
- [[Batchscript,Introduction.md|Batch script: Introduction]]
- [[Batchscript,Scriptcommands.md|Script commands]] -- assignment syntax using data names
- [[Batchscript,Examplesofsettingdata.md|Examples of setting data]] -- examples using data names with indices
