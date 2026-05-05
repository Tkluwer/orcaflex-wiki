---
title: "LicenceNotFoundHandlerProc"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/LicenceNotFoundHandlerProc.htm"
source_hash: "cb8c308a878446e2de95c923fb78abaac92c7711.html"
topics: [callback, licence, error-handling]
---
# LicenceNotFoundHandlerProc

## Signature
```c
void __stdcall LicenceNotFoundHandlerProc(
    int Action,
    BOOL *lpAttemptReconnection,
    INT_PTR *lpData
);
```

## Purpose
Application-defined callback function that is called if the program licence cannot be found. This callback function is specified by calling `C_RegisterLicenceNotFoundHandler`.

## Parameters
| Name | Direction | Description |
|------|-----------|-------------|
| Action | IN | An integer value identifying the current stage of the licence reconnection. Can be: `lrBegin` (initial call), `lrContinue` (repeated after failed reconnection attempts), or `lrEnd` (final call). |
| lpAttemptReconnection | IN/OUT | Points to a `BOOL` variable which determines whether reconnection should be attempted -- set non-zero to attempt reconnection. |
| lpData | IN/OUT | Points to an application-defined value that can be used to maintain state between successive invocations of the callback. |

## Notes

### Call Sequence
If a callback is registered and the licence cannot be found, the callback is called in this sequence:

1. **lrBegin**: Initial call. If `*lpAttemptReconnection` is non-zero on return, the program attempts to reconnect.
2. **lrContinue**: Called repeatedly after each failed reconnection attempt until either reconnection succeeds or `*lpAttemptReconnection` is set to zero.
3. **lrEnd**: Final call for cleanup. `*lpAttemptReconnection` indicates outcome: zero means reconnection was not attempted (failed), non-zero means reconnection succeeded.

### Threading Context
This callback can be invoked at any time when a licence check fails. The implementation should be thread-safe and non-blocking where possible, though the example demonstrates using `Sleep` for retry delay.

## Example
```c
void __stdcall LicenceNotFoundHandlerProc(int Action, BOOL *lpAttemptReconnection, INT_PTR *lpData)
{
    switch (Action)
    {
        case lrBegin:
            Sleep(60*1000); // wait for a minute
            *lpAttemptReconnection = TRUE;
            *lpData = 1; // initialise reconnection attempt count
            return;
        case lrContinue:
            *lpAttemptReconnection = *lpData < 10; // stop after 10 failures
            *lpData++; // increment reconnection count
            if (*lpAttemptReconnection)
                Sleep(60*1000); // wait for a minute
            return;
        case lrEnd:
            ; // test *lpAttemptReconnection to determine whether connection succeeded
    }
}
```

## See Also
- [[C_RegisterLicenceNotFoundHandler]]
