---
title: "C_ExchangeObjects"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_ExchangeObjects(TOrcFxAPIHandle ObjectHandle1, TOrcFxAPIHandle ObjectHandle2, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_ExchangeObjects.htm"
source_hash: "9ac0a9741f79cecd67ade45ae247579d517bbfe2.html"
topics: ["general", "objects", "sorting"]
related_functions: []
---
# C_ExchangeObjects

## Signature
```c
void C_ExchangeObjects(
    TOrcFxAPIHandle ObjectHandle1,
    TOrcFxAPIHandle ObjectHandle2,
    int *lpStatus
);
```

## Description
`C_ExchangeObjects` changes the order in which objects appear in their containing list by exchanging them. This function can be used to implement sorting functions that can re-order objects in a model according to, for example, their names.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle1 | TOrcFxAPIHandle | IN | The handle to the first object. |
| ObjectHandle2 | TOrcFxAPIHandle | IN | The handle to the second object. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |
