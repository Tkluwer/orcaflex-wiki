---
title: "C_DestroyFatigue"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_DestroyFatigue(TOrcFxAPIHandle FatigueHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_DestroyFatigue.htm"
source_hash: "8fbb09fc548ad6ba6d226c2e3b51fc6d47198db1.html"
topics: ["fatigue", "destroy"]
related_functions: ["C_CreateFatigue.md"]
---
# C_DestroyFatigue

## Signature
```c
void C_DestroyFatigue(
    TOrcFxAPIHandle FatigueHandle,
    int *lpStatus
);
```

## Description
`C_DestroyFatigue` disposes of the resources associated with a fatigue analysis object.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| FatigueHandle | TOrcFxAPIHandle | IN | The handle of the fatigue analysis object to destroy. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_CreateFatigue.md]] -- creates a fatigue analysis object
