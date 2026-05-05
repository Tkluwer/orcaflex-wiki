---
title: "C_GetRestartParentFileName"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetRestartParentFileName(LPCTSTR lpFileName, TOrcFxAPIHandle *lpBufferHandle, int64_t *lpBufferLen, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetRestartParentFileName.htm"
source_hash: "3848687163304424028c0ca099b17e54840c3440.html"
topics: [c-api, general, restart]
related_functions: ["C_GetRestartParentFileNames.md", "C_CopyBuffer.md", "C_FreeBuffer.md"]
---
# C_GetRestartParentFileName

## Signature
```c
void C_GetRestartParentFileName(
    LPCTSTR lpFileName,
    TOrcFxAPIHandle *lpBufferHandle,
    int64_t *lpBufferLen,
    int *lpStatus
);
```

## Description
Call `C_GetRestartParentFileName` to obtain the parent file name for a restart analysis file.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| lpFileName | LPCTSTR | IN | Points to a null-terminated string containing the name of the restart analysis file. This can be either a data file (`.dat` or `.yml`) or a simulation file (`.sim`). |
| lpBufferHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which a handle to the buffer containing the parent file name will be returned. |
| lpBufferLen | int64_t* | OUT | Points to a variable in which the length of the buffer containing the parent file name will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The parent file name is returned via a buffer handle, and status via `lpStatus`. |

## Remarks
The parent file name is returned as a null-terminated string. If the specified file is not a restart file then the empty string is returned.

In order to extract the contents of the buffer, you must follow the call to `C_GetRestartParentFileName` with calls to [[C_CopyBuffer.md]] and [[C_FreeBuffer.md]]. Use the value returned in `lpBufferLen` to allocate a suitably sized buffer. Pass this to [[C_CopyBuffer.md]] to perform the copy. Finally, call [[C_FreeBuffer.md]] to free the buffer handle.

Such code typically looks like this:

```c
TOrcFxAPIHandle BufferHandle;
int64_t BufferLen;
int Status;
C_GetRestartParentFileNameW(ChildFileName, &BufferHandle, &BufferLen, &Status);
std::wstring parentFileName;
parentFileName.resize(BufferLen / sizeof(wchar_t));
C_CopyBuffer(BufferHandle, reinterpret_cast<unsigned char*>(&parentFileName[0]), BufferLen, &Status);
C_FreeBuffer(BufferHandle, &Status);
parentFileName.resize(parentFileName.size() - 1); // remove null terminator
```

Note that, for the sake of brevity, error checking has been omitted from the above code.

## Unicode and ANSI
The Unicode function name is `C_GetRestartParentFileNameW` and the ANSI function name is `C_GetRestartParentFileNameA`.

## See Also
- [[C_CopyBuffer.md]] -- copies buffer contents to caller's memory
- [[C_FreeBuffer.md]] -- frees a buffer
- [[C_GetRestartParentFileNames.md]] -- gets the full chain of parent file names for a loaded model
