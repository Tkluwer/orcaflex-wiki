---
title: "C_ForceInMemoryLogging"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_ForceInMemoryLogging(TOrcFxAPIHandle ModelHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_ForceInMemoryLogging.htm"
source_hash: "5d1189abe4e5968eab1de58beec491b34ec32ff2.html"
topics: ["general", "logging"]
related_functions: ["C_DefaultInMemoryLogging.md", "C_DisableInMemoryLogging.md", "C_UseVirtualLogging.md", "C_CreateModel.md"]
---
# C_ForceInMemoryLogging

## Signature
```c
void C_ForceInMemoryLogging(
    TOrcFxAPIHandle ModelHandle,
    int *lpStatus
);
```

## Description
Call `C_ForceInMemoryLogging` to force all log files to be stored in memory.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## Notes
- See the remarks for `C_DisableInMemoryLogging` for detailed explanation of log file storage strategies.
- Existing log files are not converted between disk files and in-memory files. Therefore the typical use is to call this function immediately after calling `C_CreateModel`.

## See Also
- [[C_DefaultInMemoryLogging.md]] -- uses the default logging storage policy
- [[C_DisableInMemoryLogging.md]] -- forces log files to disk
- [[C_UseVirtualLogging.md]] -- uses virtual logging
