---
title: "C_GetRestartParentFileNames"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetRestartParentFileNames(TOrcFxAPIHandle ModelHandle, TOrcFxAPIHandle *lpBufferHandle, int64_t *lpBufferLen, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetRestartParentFileNames.htm"
source_hash: "de1cad78fb8045b1d8297fe59fbb86b65315ce06.html"
topics: [c-api, general, restart]
related_functions: ["C_GetRestartParentFileName.md", "C_CopyBuffer.md", "C_FreeBuffer.md"]
---
# C_GetRestartParentFileNames

## Signature
```c
void C_GetRestartParentFileNames(
    TOrcFxAPIHandle ModelHandle,
    TOrcFxAPIHandle *lpBufferHandle,
    int64_t *lpBufferLen,
    int *lpStatus
);
```

## Description
Call `C_GetRestartParentFileNames` to obtain the full chain of parent file names for a restart analysis model.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpBufferHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which a handle to the buffer containing the parent file names will be returned. |
| lpBufferLen | int64_t* | OUT | Points to a variable in which the length of the buffer containing the parent file names will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The parent file names are returned via a buffer handle, and status via `lpStatus`. |

## Remarks
The parent file names are returned as a `double` null-terminated list of strings.

In order to extract the contents of the buffer, you must follow the call to `C_GetRestartParentFileNames` with calls to [[C_CopyBuffer.md]] and [[C_FreeBuffer.md]]. Use the value returned in `lpBufferLen` to allocate a suitably sized buffer. Pass this to [[C_CopyBuffer.md]] to perform the copy. Finally, call [[C_FreeBuffer.md]] to free the buffer handle.

Such code typically looks like this:

```c
TOrcFxAPIHandle BufferHandle;
int64_t BufferLen;
int Status;
C_GetRestartParentFileNamesW(ModelHandle, &BufferHandle, &BufferLen, &Status);
std::vector<wchar_t> fileNameBuffer(BufferLen / sizeof(wchar_t));
C_CopyBuffer(BufferHandle, reinterpret_cast<unsigned char*>(&fileNameBuffer[0]), BufferLen, &Status);
C_FreeBuffer(BufferHandle, &Status);
std::vector<std::wstring> parentFileNames;
for (const wchar_t *pszz = &fileNameBuffer[0]; *pszz; pszz += wcslen(pszz) + 1)
    parentFileNames.push_back(pszz);
```

Note that, for the sake of brevity, error checking has been omitted from the above code.

## Unicode and ANSI
The Unicode function name is `C_GetRestartParentFileNamesW` and the ANSI function name is `C_GetRestartParentFileNamesA`.

## See Also
- [[C_CopyBuffer.md]] -- copies buffer contents to caller's memory
- [[C_FreeBuffer.md]] -- frees a buffer
- [[C_GetRestartParentFileName.md]] -- gets the parent file name for a single restart file
