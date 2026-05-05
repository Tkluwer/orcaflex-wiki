---
title: "C_RegisterLicenceNotFoundHandler"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_RegisterLicenceNotFoundHandler(TLicenceNotFoundHandlerProc LicenceNotFoundHandlerProc, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_RegisterLicenceNotFoundHandler.htm"
source_hash: "f7dfe56cd659996e3f422521d8a845487fad623d.html"
topics: [licensing, callback, handler]
related_functions: []
---
# C_RegisterLicenceNotFoundHandler

## Signature
```c
void C_RegisterLicenceNotFoundHandler(
    TLicenceNotFoundHandlerProc LicenceNotFoundHandlerProc,
    int *lpStatus
);
```

## Description
`C_RegisterLicenceNotFoundHandler` is used to register an application-defined callback function that can be called if the program licence cannot be found. If the licence cannot be found, and a handler callback is registered, then the callback will be invoked to allow the application to determine if and how to attempt reconnection.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| LicenceNotFoundHandlerProc | TLicenceNotFoundHandlerProc | IN | The callback function that is called in case the licence cannot be found. Pass `NULL` to remove the handler. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[LicenceNotFoundHandlerProc.md]] -- callback function prototype
