---
title: "C_SaveSymmetrisedDiffractionBodyMesh"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SaveSymmetrisedDiffractionBodyMesh(TOrcFxAPIHandle DiffractionHandle, int Symmetry, double ClippingTolerance, LPCSTR lpFileName, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SaveSymmetrisedDiffractionBodyMesh.htm"
source_hash: "8a1c95a2be2432b712cc2c44f1e919f420aad3b6.html"
topics: [save, diffraction, mesh, symmetry, wamit, gdf, orcawave]
related_functions: ["C_CreateDiffraction.md"]
---
# C_SaveSymmetrisedDiffractionBodyMesh

## Signature
```c
void C_SaveSymmetrisedDiffractionBodyMesh(
    TOrcFxAPIHandle DiffractionHandle,
    int Symmetry,
    double ClippingTolerance,
    LPCSTR lpFileName,
    int *lpStatus
);
```

## Description
Call `C_SaveSymmetrisedDiffractionBodyMesh` to save a symmetrised body mesh for the selected body as a WAMIT `.gdf` file.

The contents of the body's original mesh file are clipped along the specified symmetry plane(s). That is, panels on the negative side of the plane are removed and any panels which straddle the plane are clipped to remove the portion on the negative side. The `ClippingTolerance` parameter, which must be positive, specifies a length that is used by this method in the same way that waterline Z tolerance is used when OrcaWave clips a body mesh along the free surface.

**Unicode/ANSI**: The Unicode function name is `C_SaveSymmetrisedDiffractionBodyMeshW` and the ANSI function name is `C_SaveSymmetrisedDiffractionBodyMeshA`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| DiffractionHandle | TOrcFxAPIHandle | IN | The diffraction handle returned by `C_CreateDiffraction`. |
| Symmetry | int | IN | Must be one of `msXZ`, `msYZ` or `msXZYZ`. |
| ClippingTolerance | double | IN | Must be positive. Specifies a length used for clipping panels that straddle the symmetry plane. |
| lpFileName | LPCSTR | IN | Points to a null-terminated string containing the name of the exported mesh file. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |
