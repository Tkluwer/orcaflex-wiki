---
title: "C_DefaultInMemoryLogging"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_DefaultInMemoryLogging(TOrcFxAPIHandle ModelHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_DefaultInMemoryLogging.htm"
source_hash: "95df53566de770820d44983c0e68175d57d0788c.html"
topics: ["general", "logging"]
related_functions: ["C_DisableInMemoryLogging.md", "C_ForceInMemoryLogging.md", "C_UseVirtualLogging.md", "C_CreateModel.md"]
---
# C_DefaultInMemoryLogging

## Signature
```c
void C_DefaultInMemoryLogging(
    TOrcFxAPIHandle ModelHandle,
    int *lpStatus
);
```

## Description
Call `C_DefaultInMemoryLogging` to use the default logging storage policy. Log files will be stored in-memory when sufficient memory is available, otherwise log files will be stored on disk.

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
Existing log files are not converted between disk files and in-memory files. Therefore the typical use is to call this function immediately after calling `C_CreateModel`.

See the remarks for `C_DisableInMemoryLogging`.

## See Also
- [[C_DisableInMemoryLogging.md]] -- disables in-memory logging
- [[C_ForceInMemoryLogging.md]] -- forces in-memory logging
- [[C_UseVirtualLogging.md]] -- uses virtual logging
