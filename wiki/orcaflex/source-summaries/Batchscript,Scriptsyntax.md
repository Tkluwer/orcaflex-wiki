---
title: "Batch script: Script syntax"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Batchscript,Scriptsyntax.htm"
toc_path: "Automation|Batch script"
source_hash: "f422cdf787beac36690fd9c1e1c40ce1fab248f9.html"
topics: [automation, batch-script, syntax, reference, legacy]
entities_referenced: [Batch script]
concepts_referenced: [batch-script, script-syntax, quoting, case-sensitivity, relative-paths, variation-models]
related_pages: ["Batchscript,Introduction.md", "Batchscript,Scriptcommands.md"]
last_ingested: "2026-05-05"
---
# Batch script: Script syntax

## Summary
This page defines the syntax for OrcaFlex batch script files. A script consists of commands (obeyed sequentially) and comments (ignored). Commands are either directives with arguments or assignments. The page covers quoting rules for values containing spaces or non-alphanumeric characters, case insensitivity, and relative path resolution.

## Key Content

**Warning:** Support for batch script is maintained solely for historical reasons. The preferred way to specify variations on a base data file is to use text data files, specifically variation models. The OrcaFlex spreadsheet offers a facility to generate these text data files.

### Script Structure
A batch script is made up of commands (obeyed sequentially) and comments (ignored). A comment is a line that is either blank or on which the first non-blank characters are `//`.

### Command Types
A command can be:

1. **Directive** followed by one or more arguments, optionally separated by whitespace (spaces or tabs). Example: `load c:\temp\test.dat`

2. **Assignment** of the form `DataName=value`, with optional whitespace separators. Example: `Length = 55.0`

### Syntax Rules

- Directives, data names, and object names are all **case independent**.
- If a script includes a relative file name, it is taken to be relative to the directory from which the script was loaded.
- **File names, arguments, variables, or values containing spaces or non-alphanumeric characters must be enclosed in single or double quotes** and must not contain the same quote character used to enclose them.

Valid quoting examples:
- `'6" pipe'` -- double quote inside, so enclose in single quotes
- `"200' riser"` -- single quote inside, so enclose in double quotes

Invalid examples:
- `6 inch pipe` -- contains spaces, needs quotes
- `6"pipe` -- contains double quote, needs single quotes
- `'6' pipe'` -- contains single quote, needs double quotes instead

## Cross-References
- [[Batchscript,Introduction.md|Batch script: Introduction]]
- [[Batchscript,Scriptcommands.md|Script commands]] -- available commands
- [[Relativepaths.md|Relative paths]]
