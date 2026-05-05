---
title: "C_SaveSpreadsheetMem"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SaveSpreadsheetMem(TOrcFxAPIHandle ObjectHandle, int SpreadsheetType, int SpreadsheetFileType, void *lpParameters, TOrcFxAPIHandle *lpBufferHandle, int64_t *lpBufferLen, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SaveSpreadsheetMem.htm"
source_hash: "bdd1e1da53e54f5ab0cf01edf05560bab7a92b8e.html"
topics: [save, spreadsheet, results, memory-output]
related_functions: ["C_SaveSpreadsheet.md", "C_CopyBuffer.md", "C_FreeBuffer.md"]
---
# C_SaveSpreadsheetMem

## Signature
```c
void C_SaveSpreadsheetMem(
    TOrcFxAPIHandle ObjectHandle,
    int SpreadsheetType,
    int SpreadsheetFileType,
    void *lpParameters,
    TOrcFxAPIHandle *lpBufferHandle,
    int64_t *lpBufferLen,
    int *lpStatus
);
```

## Description
Call `C_SaveSpreadsheetMem` to save a spreadsheet to memory.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | See the `ObjectHandle` parameter of `C_SaveSpreadsheet`. |
| SpreadsheetType | int | IN | See the `SpreadsheetType` parameter of `C_SaveSpreadsheet`. |
| SpreadsheetFileType | int | IN | One of `sftCsv`, `sftTab` or `sftXlsx`, to indicate the format used to save the spreadsheet. |
| lpParameters | void* | IN | See the `lpParameters` parameter of `C_SaveSpreadsheet`. |
| lpBufferHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which a handle to the saved buffer will be returned. |
| lpBufferLen | int64_t* | OUT | Points to a variable in which the length of the saved buffer will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## Remarks
In order to extract the contents of the buffer, you must follow the call to `C_SaveSpreadsheetMem` with calls to `C_CopyBuffer` and `C_FreeBuffer`. Use the value returned in `lpBufferLen` to allocate a suitably sized buffer. Pass this to `C_CopyBuffer` to perform the copy. Finally, call `C_FreeBuffer` to free the buffer handle.

Such code typically looks like this:
```c
TOrcFxAPIHandle BufferHandle;
int64_t BufferLen;
int Status;
C_SaveSpreadsheetMem(ObjectHandle, SpreadsheetType, SpreadsheetFileType, &Parameters, &BufferHandle, &BufferLen, &Status);
unsigned char *lpBuffer = new unsigned char[BufferLen];
C_CopyBuffer(BufferHandle, lpBuffer, BufferLen, &Status);
C_FreeBuffer(BufferHandle, &Status);
// use lpBuffer
delete[] lpBuffer;
```
Note that, for the sake of brevity, error checking has been omitted from the above code.

## See Also
- [[C_SaveSpreadsheet.md]] -- save spreadsheet to file
- [[C_CopyBuffer.md]] -- copy buffer contents
- [[C_FreeBuffer.md]] -- free buffer handle
